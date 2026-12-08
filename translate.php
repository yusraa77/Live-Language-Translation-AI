<?php include 'header.php'; ?>

<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;500;700&display=swap" rel="stylesheet">

<style>
.card {
    width: 700px;
    max-width: 95%;
    margin: 40px auto;
    padding: 30px;
    border-radius: 20px;
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(20px);
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
}

.lang-bar {
    display: flex;
    gap: 10px;
    margin: 15px 0;
    align-items: center;
}

.lang-bar select {
    flex: 1;
    padding: 10px 12px;
    border-radius: 10px;
    border: 1px solid rgba(255, 255, 255, 0.15);
    background: rgba(20, 24, 38, 0.9);
    color: #fff;
}

textarea {
    width: 100%;
    height: 120px;
    border-radius: 12px;
    border: none;
    padding: 15px;
    margin: 10px 0;
    background: rgba(255, 255, 255, 0.08);
    color: white;
    box-sizing: border-box;
}

.buttons {
    display: flex;
    gap: 10px;
    margin-top: 8px;
}

button {
    flex: 1;
    padding: 12px;
    border-radius: 10px;
    border: none;
    cursor: pointer;
    color: white;
    font-weight: 500;
    background: rgba(255, 255, 255, 0.14);
}

button:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}

.primary {
    background: linear-gradient(to bottom right, #5195A8, #70EAFF);
    color: #0f172a;
    font-weight: 700;
}

.status-msg {
    margin-top: 12px;
    font-size: 14px;
    color: #cbd5e1;
    min-height: 20px;
}

.status-msg.error {
    color: #f87171;
}

.features {
    display: flex;
    justify-content: space-around;
    flex-wrap: wrap;
    gap: 20px;
    padding: 50px 20px;
}

.feature {
    text-align: center;
    max-width: 200px;
}

.feature img {
    width: 80px;
    margin-bottom: 10px;
}

.footer {
    text-align: center;
    padding: 20px;
    color: #aaa;
}
</style>

<div class="features">
    <div class="feature">
        <img src="https://cdn-icons-png.flaticon.com/512/727/727245.png" alt="Speech Recognition">
        <h3>Speech Recognition</h3>
        <p>Convert voice to text instantly</p>
    </div>

    <div class="feature">
        <img src="https://cdn-icons-png.flaticon.com/512/3898/3898082.png" alt="AI Translation">
        <h3>AI Translation</h3>
        <p>Smart neural translation engine</p>
    </div>

    <div class="feature">
        <img src="https://cdn-icons-png.flaticon.com/512/727/727240.png" alt="Voice Output">
        <h3>Voice Output</h3>
        <p>Listen to translated speech</p>
    </div>
</div>

<div class="card">
    <h2>🎤 Live Translation</h2>

    <div class="lang-bar">
        <select id="sourceLang" aria-label="Source Language">
            <option value="auto" selected>Source: Auto Detect</option>
            <option value="en">English (en)</option>
            <option value="ar">Arabic (ar)</option>
        </select>
        <span>⇄</span>
        <select id="targetLang" aria-label="Target Language">
            <option value="auto" selected>Target: Other Language</option>
            <option value="ar">Arabic (ar)</option>
            <option value="en">English (en)</option>
        </select>
    </div>

    <textarea id="sourceText" maxlength="5000" placeholder="Speak or type here..."></textarea>

    <div class="buttons">
        <button type="button" id="recordBtn">🎤 Record</button>
        <button type="button" class="primary" id="translateBtn">Translate</button>
    </div>

    <textarea id="translatedText" placeholder="Translated text..." readonly></textarea>

    <div class="buttons">
        <button type="button" class="primary" id="playAudioBtn">🔊 Play Audio</button>
    </div>

    <div id="statusMsg" class="status-msg"></div>
</div>

<script src="../js/app.js"></script>

<?php include 'footer.php'; ?>