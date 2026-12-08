const API_BASE = "http://127.0.0.1:5000/api/v1";

const sourceTextEl = document.getElementById("sourceText");
const translatedTextEl = document.getElementById("translatedText");
const sourceLangEl = document.getElementById("sourceLang");
const targetLangEl = document.getElementById("targetLang");
const recordBtn = document.getElementById("recordBtn");
const translateBtn = document.getElementById("translateBtn");
const playAudioBtn = document.getElementById("playAudioBtn");
const statusMsgEl = document.getElementById("statusMsg");

let lastTargetLang = "ar";
let mediaRecorder = null;
let audioChunks = [];
let isRecording = false;
let currentAudio = null;

function setStatus(msg, isError = false) {
    statusMsgEl.textContent = msg || "";
    statusMsgEl.classList.toggle("error", Boolean(isError));
}

async function parseApiError(response) {
    try {
        const data = await response.json();
        return data.error || `Request failed (${response.status})`;
    } catch {
        return `Request failed (${response.status})`;
    }
}

// 1) Translate Text -> POST /api/v1/translate
async function translateText() {
    const text = sourceTextEl.value.trim();
    if (!text) {
        setStatus("Please enter or record text first.", true);
        return;
    }

    translateBtn.disabled = true;
    setStatus("Translating...");

    try {
        const payload = {
            text,
            source_lang: sourceLangEl.value,
            target_lang: targetLangEl.value,
            with_audio: false
        };

        const response = await fetch(`${API_BASE}/translate`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            throw new Error(await parseApiError(response));
        }

        const data = await response.json();
        translatedTextEl.value = data.translated_text || "";


        fetch("../user/save_history.php", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                request: payload,
                response: data
            })
        }).catch((saveErr) => {
            console.warn("Failed to save translation history:", saveErr);
        });


        if (data.target_lang) {
            lastTargetLang = data.target_lang;
        }

        const warningText = Array.isArray(data.warnings) && data.warnings.length
            ? ` (${data.warnings.join(" | ")})`
            : "";
        setStatus(`Done (${data.source_lang} → ${data.target_lang}).${warningText}`);
    } catch (err) {
        setStatus(err.message || "Translation error.", true);
    } finally {
        translateBtn.disabled = false;
    }
}

// 2) Synthesize Speech -> POST /api/v1/synthesize
async function playTranslatedAudio() {
    const text = translatedTextEl.value.trim();
    if (!text) {
        setStatus("No translated text to play.", true);
        return;
    }

    const lang = targetLangEl.value === "auto" ? lastTargetLang : targetLangEl.value;
    playAudioBtn.disabled = true;
    setStatus("Generating audio...");

    try {
        const response = await fetch(`${API_BASE}/synthesize`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                text,
                lang,
                raw: false
            })
        });

        if (!response.ok) {
            throw new Error(await parseApiError(response));
        }

        const data = await response.json();
        if (!data.data) {
            throw new Error("Audio data was not returned.");
        }

        if (currentAudio) {
            currentAudio.pause();
        }
        currentAudio = new Audio(`data:audio/${data.format || "mp3"};base64,${data.data}`);
        await currentAudio.play();
        setStatus(`Playing (${data.voice || lang})...`);
    } catch (err) {
        setStatus(err.message || "Audio playback failed.", true);
    } finally {
        playAudioBtn.disabled = false;
    }
}

// 3) Record & Transcribe -> POST /api/v1/transcribe
function pickSupportedMimeType() {
    const candidates = [
        "audio/webm;codecs=opus",
        "audio/webm",
        "audio/ogg;codecs=opus",
        "audio/ogg"
    ];
    if (typeof MediaRecorder === "undefined" || !MediaRecorder.isTypeSupported) {
        return "";
    }
    return candidates.find((type) => MediaRecorder.isTypeSupported(type)) || "";
}

function encodeWavFromAudioBuffer(audioBuffer) {
    const numChannels = 1; // mono channel
    const sampleRate = audioBuffer.sampleRate;
    const samples = audioBuffer.getChannelData(0);
    const bytesPerSample = 2; // 16-bit PCM
    const blockAlign = numChannels * bytesPerSample;
    const byteRate = sampleRate * blockAlign;
    const dataSize = samples.length * bytesPerSample;
    const buffer = new ArrayBuffer(44 + dataSize);
    const view = new DataView(buffer);

    function writeString(offset, str) {
        for (let i = 0; i < str.length; i++) {
            view.setUint8(offset + i, str.charCodeAt(i));
        }
    }

    // RIFF header
    writeString(0, "RIFF");
    view.setUint32(4, 36 + dataSize, true);
    writeString(8, "WAVE");

    // fmt subchunk
    writeString(12, "fmt ");
    view.setUint32(16, 16, true); // PCM chunk size
    view.setUint16(20, 1, true);  // PCM format = 1
    view.setUint16(22, numChannels, true);
    view.setUint32(24, sampleRate, true);
    view.setUint32(28, byteRate, true);
    view.setUint16(32, blockAlign, true);
    view.setUint16(34, bytesPerSample * 8, true);

    // data subchunk
    writeString(36, "data");
    view.setUint32(40, dataSize, true);

    let offset = 44;
    for (let i = 0; i < samples.length; i++) {
        const s = Math.max(-1, Math.min(1, samples[i]));
        view.setInt16(offset, s < 0 ? s * 0x8000 : s * 0x7fff, true);
        offset += 2;
    }

    return new Blob([buffer], { type: "audio/wav" });
}

async function convertBlobToWav(blob) {
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    const audioContext = new AudioCtx();
    try {
        const arrayBuffer = await blob.arrayBuffer();
        const decodedBuffer = await audioContext.decodeAudioData(arrayBuffer);
        return encodeWavFromAudioBuffer(decodedBuffer);
    } finally {
        await audioContext.close();
    }
}

async function toggleRecording() {
    if (isRecording && mediaRecorder) {
        mediaRecorder.stop();
        return;
    }

    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
        setStatus("Microphone access is not supported in this browser.", true);
        return;
    }

    try {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        audioChunks = [];
        const mimeType = pickSupportedMimeType();
        mediaRecorder = mimeType ? new MediaRecorder(stream, { mimeType }) : new MediaRecorder(stream);

        mediaRecorder.ondataavailable = (event) => {
            if (event.data && event.data.size > 0) {
                audioChunks.push(event.data);
            }
        };

        mediaRecorder.onstop = async () => {
            isRecording = false;
            recordBtn.textContent = "🎤 Record";
            stream.getTracks().forEach((track) => track.stop());

            if (!audioChunks.length) {
                setStatus("No audio captured. Please try again.", true);
                return;
            }

            const actualType = mediaRecorder.mimeType || mimeType || "audio/webm";
            const rawBlob = new Blob(audioChunks, { type: actualType });

            recordBtn.disabled = true;
            setStatus("Preparing WAV audio...");

            try {
                let uploadBlob = rawBlob;
                let fileName = actualType.includes("ogg") ? "recording.ogg" : "recording.webm";

                try {
                    uploadBlob = await convertBlobToWav(rawBlob);
                    fileName = "recording.wav";
                } catch (convErr) {
                    console.warn("WAV conversion fallback to raw blob:", convErr);
                }

                const formData = new FormData();
                formData.append("audio", uploadBlob, fileName);
                if (sourceLangEl.value !== "auto") {
                    formData.append("language", sourceLangEl.value);
                }

                setStatus("Transcribing audio...");
                const response = await fetch(`${API_BASE}/transcribe`, {
                    method: "POST",
                    body: formData
                });

                if (!response.ok) {
                    throw new Error(await parseApiError(response));
                }

                const data = await response.json();
                sourceTextEl.value = data.text || "";
                setStatus(`Transcribed (${data.lang || "auto"}).`);
            } catch (err) {
                setStatus(err.message || "Transcription failed.", true);
            } finally {
                recordBtn.disabled = false;
            }
        };

        mediaRecorder.start();
        isRecording = true;
        recordBtn.textContent = "⏹ Stop Recording";
        setStatus("Recording... speak now.");
    } catch {
        setStatus("Microphone permission denied or unavailable.", true);
    }
}

translateBtn.addEventListener("click", translateText);
playAudioBtn.addEventListener("click", playTranslatedAudio);
recordBtn.addEventListener("click", toggleRecording);