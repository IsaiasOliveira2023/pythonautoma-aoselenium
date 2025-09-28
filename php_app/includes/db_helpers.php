<?php
function h($s) { return htmlspecialchars($s ?? '', ENT_QUOTES, 'UTF-8'); }

function fetch_all($mysqli, $sql, $params = []) {
    $stmt = $mysqli->prepare($sql);
    if ($params) {
        $types = str_repeat('s', count($params));
        $stmt->bind_param($types, ...$params);
    }
    $stmt->execute();
    $result = $stmt->get_result();
    return $result->fetch_all(MYSQLI_ASSOC);
}

function fetch_one($mysqli, $sql, $params = []) {
    $rows = fetch_all($mysqli, $sql, $params);
    return $rows ? $rows[0] : null;
}
?>
