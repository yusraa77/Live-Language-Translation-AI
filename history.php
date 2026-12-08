<?php
require_once('../backend/db.php'); // عدّل المسار لو ملف الاتصال في مجلد أعلى مثل ../db.php

include 'header.php';

$filterPair = isset($_GET['pair']) ? trim($_GET['pair']) : '';
$searchText = isset($_GET['q']) ? trim($_GET['q']) : '';

$where = [];
$params = [];
$types = "";

if ($filterPair === 'en_ar') {
    $where[] = "`source_lang` = 'en' AND `target_lang` = 'ar'";
} elseif ($filterPair === 'ar_en') {
    $where[] = "`source_lang` = 'ar' AND `target_lang` = 'en'";
}

if ($searchText !== '') {
    $where[] = "(`source_text` LIKE ? OR `translated_text` LIKE ?)";
    $like = "%" . $searchText . "%";
    $params[] = $like;
    $params[] = $like;
    $types .= "ss";
}

$sql = "SELECT
    `id`, `source_lang`, `target_lang`,
    `source_text`, `translated_text`,
    `request_payload`, `response_payload`, `created_at`
FROM `history`";

if (!empty($where)) {
    $sql .= " WHERE " . implode(" AND ", $where);
}

$sql .= " ORDER BY `created_at` DESC, `id` DESC LIMIT 200";

$rows = [];
$stmt = mysqli_prepare($con, $sql);
if ($stmt) {
    if ($types !== "") {
        mysqli_stmt_bind_param($stmt, $types, ...$params);
    }
    if (mysqli_stmt_execute($stmt)) {
        $res = mysqli_stmt_get_result($stmt);
        while ($r = mysqli_fetch_assoc($res)) {
            $rows[] = $r;
        }
        mysqli_free_result($res);
    }
    mysqli_stmt_close($stmt);
}
?>

<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;500;700&display=swap" rel="stylesheet">

<style>
.tr-history-wrap {
    max-width: 1150px;
    margin: 40px auto;
    padding: 0 20px 60px;
}

.tr-history-card {
    background: rgba(255, 255, 255, 0.06);
    backdrop-filter: blur(20px);
    border-radius: 20px;
    padding: 28px;
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.45);
    color: #fff;
}

.tr-history-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 20px;
}

.tr-filter-form {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 20px;
}

.tr-filter-form select,
.tr-filter-form input {
    padding: 9px 12px;
    border-radius: 10px;
    border: 1px solid rgba(255, 255, 255, 0.16);
    background: rgba(20, 24, 38, 0.9);
    color: #fff;
    font-size: 14px;
}

.tr-filter-btn {
    padding: 9px 18px;
    border-radius: 10px;
    border: none;
    background: linear-gradient(to bottom right, #5195A8, #70EAFF);
    color: #0f172a;
    font-weight: 700;
    cursor: pointer;
}

.tr-reset-btn {
    padding: 9px 14px;
    border-radius: 10px;
    background: rgba(255, 255, 255, 0.14);
    color: #fff;
    text-decoration: none;
    font-size: 14px;
    display: inline-flex;
    align-items: center;
}

.tr-table-box {
    width: 100%;
    overflow-x: auto;
}

table.tr-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 14px;
}

table.tr-table th,
table.tr-table td {
    padding: 12px 10px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    text-align: left;
    vertical-align: top;
}

table.tr-table th {
    background: rgba(255, 255, 255, 0.08);
    font-weight: 700;
}

.tr-text-cell {
    max-width: 280px;
    white-space: pre-wrap;
    word-break: break-word;
}

.tr-lang-badge {
    display: inline-block;
    padding: 3px 9px;
    border-radius: 999px;
    background: rgba(112, 234, 255, 0.18);
    color: #70EAFF;
    font-weight: 600;
    font-size: 12px;
    white-space: nowrap;
}

.tr-view-btn {
    padding: 6px 10px;
    border-radius: 8px;
    border: none;
    background: rgba(255, 255, 255, 0.16);
    color: #fff;
    cursor: pointer;
    font-size: 12px;
    white-space: nowrap;
}

.tr-view-btn:hover {
    background: rgba(255, 255, 255, 0.26);
}

.tr-modal-bg {
    display: none;
    position: fixed;
    inset: 0;
    background: rgba(0, 0, 0, 0.7);
    z-index: 9999;
    justify-content: center;
    align-items: center;
    padding: 20px;
}

.tr-modal {
    background: #141826;
    color: #fff;
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 16px;
    max-width: 760px;
    width: 100%;
    max-height: 85vh;
    overflow-y: auto;
    padding: 24px;
}

.tr-modal-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 14px;
}

.tr-modal-close {
    background: #ef4444;
    color: #fff;
    border: none;
    border-radius: 8px;
    padding: 6px 12px;
    cursor: pointer;
    font-weight: 700;
}

.tr-modal pre {
    background: #0b0e17;
    color: #e2e8f0;
    padding: 14px;
    border-radius: 10px;
    overflow-x: auto;
    font-size: 13px;
}
</style>

<div class="tr-history-wrap">
    <div class="tr-history-card">
        <div class="tr-history-header">
            <h2>Translation History</h2>
            <span>Showing <?= count($rows) ?> record(s)</span>
        </div>

        <form method="get" action="" class="tr-filter-form">
            <select name="pair" aria-label="Filter by language direction">
                <option value="" <?= $filterPair === '' ? 'selected' : '' ?>>All Directions</option>
                <option value="en_ar" <?= $filterPair === 'en_ar' ? 'selected' : '' ?>>English → Arabic (en → ar)
                </option>
                <option value="ar_en" <?= $filterPair === 'ar_en' ? 'selected' : '' ?>>Arabic → English (ar → en)
                </option>
            </select>

            <input type="text" name="q" value="<?= htmlspecialchars($searchText) ?>"
                placeholder="Search source or translated text...">

            <button type="submit" class="tr-filter-btn">Filter</button>
            <a href="history.php" class="tr-reset-btn">Reset</a>
        </form>

        <div class="tr-table-box">
            <table class="tr-table">
                <thead>
                    <tr>
                        <th>#</th>
                        <th>Date / Time</th>
                        <th>Direction</th>
                        <th>Source Text</th>
                        <th>Translated Text</th>
                        <th>JSON</th>
                    </tr>
                </thead>
                <tbody>
                    <?php if (empty($rows)): ?>
                    <tr>
                        <td colspan="6" style="text-align: center; padding: 24px;">No translation records found.</td>
                    </tr>
                    <?php else: ?>
                    <?php foreach ($rows as $row): ?>
                    <tr>
                        <td><?= (int)$row['id'] ?></td>
                        <td><?= htmlspecialchars($row['created_at']) ?></td>
                        <td>
                            <span class="tr-lang-badge">
                                <?= htmlspecialchars($row['source_lang']) ?> →
                                <?= htmlspecialchars($row['target_lang']) ?>
                            </span>
                        </td>
                        <td class="tr-text-cell"><?= htmlspecialchars($row['source_text']) ?></td>
                        <td class="tr-text-cell"><?= htmlspecialchars($row['translated_text']) ?></td>
                        <td>
                            <button type="button" class="tr-view-btn" data-id="<?= (int)$row['id'] ?>"
                                data-request="<?= htmlspecialchars($row['request_payload'], ENT_QUOTES, 'UTF-8') ?>"
                                data-response="<?= htmlspecialchars($row['response_payload'], ENT_QUOTES, 'UTF-8') ?>">
                                View JSON
                            </button>
                        </td>
                    </tr>
                    <?php endforeach; ?>
                    <?php endif; ?>
                </tbody>
            </table>
        </div>
    </div>
</div>

<div class="tr-modal-bg" id="tr-modal-bg">
    <div class="tr-modal">
        <div class="tr-modal-head">
            <h3 id="tr-modal-title">Translation Record</h3>
            <button type="button" class="tr-modal-close" id="tr-modal-close">✕</button>
        </div>

        <h4>Request Payload</h4>
        <pre id="tr-modal-req"></pre>

        <h4>API Response</h4>
        <pre id="tr-modal-res"></pre>
    </div>
</div>

<script>
(function() {
    const backdrop = document.getElementById("tr-modal-bg");
    const titleEl = document.getElementById("tr-modal-title");
    const reqEl = document.getElementById("tr-modal-req");
    const resEl = document.getElementById("tr-modal-res");
    const closeBtn = document.getElementById("tr-modal-close");

    function prettyJson(raw) {
        try {
            return JSON.stringify(JSON.parse(raw), null, 2);
        } catch {
            return raw || "";
        }
    }

    document.querySelectorAll(".tr-view-btn").forEach(function(btn) {
        btn.addEventListener("click", function() {
            titleEl.textContent = "Translation #" + btn.getAttribute("data-id");
            reqEl.textContent = prettyJson(btn.getAttribute("data-request"));
            resEl.textContent = prettyJson(btn.getAttribute("data-response"));
            backdrop.style.display = "flex";
        });
    });

    function closeModal() {
        backdrop.style.display = "none";
    }

    closeBtn.addEventListener("click", closeModal);
    backdrop.addEventListener("click", function(e) {
        if (e.target === backdrop) {
            closeModal();
        }
    });
})();
</script>

<?php include 'footer.php'; ?>