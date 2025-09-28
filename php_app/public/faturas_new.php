<?php require_once('../includes/config.php'); ?>
<?php require_once('../includes/db_helpers.php'); ?>
<!DOCTYPE html>
<html lang="pt-br">
<head>
<meta charset="UTF-8">
<title>Nova Fatura</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<h1>Nova Fatura</h1>
<form class="form" method="post" action="faturas_save.php">
  <label>Cliente<br>
    <select name="cliente_id" required>
      <option value="">Selecione...</option>
      <?php
        $rs = $mysqli->query('SELECT id, nome FROM clientes ORDER BY nome ASC');
        while ($r = $rs->fetch_assoc()) {
          echo '<option value="'.(int)$r['id'].'">'.htmlspecialchars($r['nome']).'</option>';
        }
      ?>
    </select>
  </label><br><br>
  <label>Valor (R$)<br><input type="number" step="0.01" name="valor" required></label><br><br>
  <label>Data de vencimento<br><input type="date" name="vencimento" required></label><br><br>
  <label>Descrição<br><input type="text" name="descricao"></label><br><br>
  <button type="submit">Emitir</button>
  <a href="index.php">Voltar</a>
</form>
</body>
</html>
