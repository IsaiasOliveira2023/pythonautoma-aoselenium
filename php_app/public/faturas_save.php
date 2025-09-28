<?php require_once('../includes/config.php'); ?>
<?php
$cliente_id = (int)($_POST['cliente_id'] ?? 0);
$valor = (float)($_POST['valor'] ?? 0);
$vencimento = $_POST['vencimento'] ?? null;
$descricao = $_POST['descricao'] ?? '';

$stmt = $mysqli->prepare('INSERT INTO faturas (cliente_id, valor, vencimento, descricao, status) VALUES (?,?,?,?, "pendente")');
$stmt->bind_param('idss', $cliente_id, $valor, $vencimento, $descricao);
if ($stmt->execute()) {
    header('Location: faturas_list.php');
    exit;
} else {
    echo 'Erro ao salvar: ' . $stmt->error;
}
?>
