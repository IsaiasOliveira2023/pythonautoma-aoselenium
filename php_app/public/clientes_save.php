<?php require_once('../includes/config.php'); ?>
<?php
$nome = $_POST['nome'] ?? '';
$telefone = $_POST['telefone'] ?? '';
$email = $_POST['email'] ?? '';
$documento = $_POST['documento'] ?? '';

$stmt = $mysqli->prepare('INSERT INTO clientes (nome, telefone, email, documento) VALUES (?,?,?,?)');
$stmt->bind_param('ssss', $nome, $telefone, $email, $documento);
if ($stmt->execute()) {
    header('Location: clientes_list.php');
    exit;
} else {
    echo 'Erro ao salvar: ' . $stmt->error;
}
?>
