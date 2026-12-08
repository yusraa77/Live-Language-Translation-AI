<?php
header("Content-Type: application/json; charset=UTF-8");
require_once('../backend/db.php'); // عدّل المسار لو ملف الاتصال في مجلد أعلى مثل ../db.php

if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(["success" => false, "error" => "Method not allowed"]);
    exit;
}

$rawInput = file_get_contents("php://input");
$data = json_decode($rawInput, true);

if (
    !is_array($data) ||
    !isset($data['request']) || !is_array($data['request']) ||
    !isset($data['response']) || !is_array($data['response'])
) {
    http_response_code(400);
    echo json_encode(["success" => false, "error" => "Invalid payload: 'request' and 'response' are required"]);
    exit;
}

$req = $data['request'];
$res = $data['response'];

$sourceText = (string)($req['text'] ?? ($res['recognized_text'] ?? ''));
$translatedText = (string)($res['translated_text'] ?? '');
$sourceLang = (string)($res['source_lang'] ?? ($req['source_lang'] ?? 'auto'));
$targetLang = (string)($res['target_lang'] ?? ($req['target_lang'] ?? 'auto'));

$requestJson = json_encode($req, JSON_UNESCAPED_UNICODE);
$responseJson = json_encode($res, JSON_UNESCAPED_UNICODE);

$sql = "INSERT INTO `history` (
    `source_lang`, `target_lang`,
    `source_text`, `translated_text`,
    `request_payload`, `response_payload`
) VALUES (?, ?, ?, ?, ?, ?)";

$stmt = mysqli_prepare($con, $sql);
if (!$stmt) {
    http_response_code(500);
    echo json_encode(["success" => false, "error" => "Database prepare failed: " . mysqli_error($con)]);
    exit;
}

mysqli_stmt_bind_param(
    $stmt,
    "ssssss",
    $sourceLang,
    $targetLang,
    $sourceText,
    $translatedText,
    $requestJson,
    $responseJson
);

if (!mysqli_stmt_execute($stmt)) {
    http_response_code(500);
    echo json_encode(["success" => false, "error" => "Database insert failed: " . mysqli_stmt_error($stmt)]);
    mysqli_stmt_close($stmt);
    exit;
}

$insertedId = mysqli_insert_id($con);
mysqli_stmt_close($stmt);

echo json_encode([
    "success" => true,
    "id" => $insertedId
]);