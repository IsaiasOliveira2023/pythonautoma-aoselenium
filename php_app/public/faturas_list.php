<?php require_once('../includes/config.php'); ?>
<?php require_once('../includes/db_helpers.php'); ?>
<!DOCTYPE html>
<html lang="pt-br">
<head>
<meta charset="UTF-8">
<title>Faturas</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<h1>Faturas</h1>
<a href="faturas_new.php">Nova</a> | <a href="index.php">Início</a>
<table>
  <thead>
    <tr><th>ID</th><th>Cliente</th><th>Valor</th><th>Vencimento</th><th>Status</th><th>Descrição</th></tr>
  </thead>
  <tbody>
    <?php
    $sql = 'SELECT f.id, c.nome AS cliente, f.valor, f.vencimento, f.status, f.descricao
            FROM faturas f JOIN clientes c ON c.id = f.cliente_id
            ORDER BY f.id DESC';
    $rs = $mysqli->query($sql);
    while ($r = $rs->fetch_assoc()): ?>
      <tr>
        <td><?= (int)$r['id'] ?></td>
        <td><?= htmlspecialchars($r['cliente']) ?></td>
        <td><?= number_format($r['valor'], 2, ',', '.') ?></td>
        <td><?= htmlspecialchars($r['vencimento']) ?></td>
        <td><?= htmlspecialchars($r['status']) ?></td>
        <td><?= htmlspecialchars($r['descricao']) ?></td>
      </tr>
    <?php endwhile; ?>
  </tbody>
</table>
</body>
</html>
