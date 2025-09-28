<?php require_once('../includes/config.php'); ?>
<?php require_once('../includes/db_helpers.php'); ?>
<!DOCTYPE html>
<html lang="pt-br">
<head>
<meta charset="UTF-8">
<title>Novo Cliente</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<h1>Novo Cliente</h1>
<form class="form" method="post" action="clientes_save.php">
  <label>Nome<br><input type="text" name="nome" required></label><br><br>
  <label>Telefone (WhatsApp)<br><input type="text" name="telefone" placeholder="+55DDDNÚMERO"></label><br><br>
  <label>E-mail<br><input type="email" name="email"></label><br><br>
  <label>Documento (CPF/CNPJ)<br><input type="text" name="documento"></label><br><br>
  <button type="submit">Salvar</button>
  <a href="index.php">Voltar</a>
</form>
</body>
</html>
