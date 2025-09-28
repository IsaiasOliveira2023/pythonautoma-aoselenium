<?php require_once('../includes/config.php'); ?>
<?php require_once('../includes/db_helpers.php'); ?>
<!DOCTYPE html>
<html lang="pt-br">
<head>
<meta charset="UTF-8">
<title>Clientes</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<h1>Clientes</h1>
<a href="clientes_new.php">Novo</a> | <a href="index.php">Início</a>
<table>
  <thead>
    <tr><th>ID</th><th>Nome</th><th>Telefone</th><th>E-mail</th><th>Documento</th></tr>
  </thead>
  <tbody>
    <?php
    $rs = $mysqli->query('SELECT * FROM clientes ORDER BY id DESC');
    while ($r = $rs->fetch_assoc()): ?>
      <tr>
        <td><?= (int)$r['id'] ?></td>
        <td><?= htmlspecialchars($r['nome']) ?></td>
        <td><?= htmlspecialchars($r['telefone']) ?></td>
        <td><?= htmlspecialchars($r['email']) ?></td>
        <td><?= htmlspecialchars($r['documento']) ?></td>
      </tr>
    <?php endwhile; ?>
  </tbody>
</table>
</body>
</html>
