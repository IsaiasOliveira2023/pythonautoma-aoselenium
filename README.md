Projeto: Sistema de Cobrança (Clientes, Faturas, PDF com QR Code, WhatsApp e E-mail)

Resumo rápido
- Backend e CRUD básico em PHP + MySQL para clientes e faturas.
- Scripts Python para: RPA (preencher formulário a partir do Excel), gerar PDFs com QR Code,
  exportar/importar planilhas, enviar WhatsApp Web e e-mail.
- Estrutura pensada para bater nos critérios de avaliação do enunciado.

Requisitos
- PHP 7.4+ (ou 8.x), servidor local (XAMPP/WAMP) e MySQL.
- Python 3.10+ com pip.
- Navegador Chrome e ChromeDriver (mesma versão do Chrome) para Selenium.
- Bibliotecas Python: reportlab, qrcode[pil], openpyxl, selenium, python-dotenv (opcional), pillow

Instalação rápida (Python)
pip install reportlab qrcode[pil] openpyxl selenium pillow python-dotenv

Banco de dados
1) Crie um banco no MySQL (ex: cobranca).
2) Execute o arquivo: php_app/sql/create_tables.sql
3) Ajuste as credenciais em: php_app/includes/config.php
4) Inicie o servidor (Apache + MySQL) e acesse: http://localhost/php_app/public/index.php

Fluxo sugerido de testes (passo a passo)
1) Cadastre 1–2 clientes manualmente (PHP).
2) Emita faturas para esses clientes (PHP).
3) Exporte faturas para Excel/CSV com python_tools/export_invoices_to_excel.py
4) Gere PDFs com QR Code de múltiplas faturas com python_tools/generate_pdfs.py
5) Envie mensagens de cobrança pelo WhatsApp Web com python_tools/whatsapp_send.py
6) Envie e-mails com anexos/links com python_tools/email_send.py
7) Atualize status na planilha após envio (scripts já fazem append/atualização de coluna Status).

Planilhas-modelo
- python_tools/data/clientes.xlsx: modelo para RPA preencher o formulário web de clientes.
- python_tools/data/faturas.xlsx: modelo (ou será gerado) para PDFs/WhatsApp/E-mail.

Segurança e limites
- Use em ambiente de testes (credenciais de e-mail e números fictícios).
- WhatsApp Web com Selenium exige que você esteja logado no WhatsApp Web no Chrome.
- Evite spam/uso indevido. Faça envios apenas para números seus/colegas (para apresentação).

Mapeamento com os critérios da avaliação
Parte 1 (2,0): CRUD PHP + RPA via Python Selenium preenchendo formulário a partir de Excel.
Parte 2 (1,5): PDF por fatura com Nome, Valor, Vencimento + QR Code, e automação para múltiplas faturas.
Parte 3 (2,5): WhatsApp Web funcional lendo planilha e disparando mensagem personalizada.
Parte 4 (2,0): Exportação/Importação Excel/CSV, leitura e atualização de Status.
Parte 5 (2,0): Envio de e-mails automáticos com assunto/corpo personalizados e anexo do PDF.

Boa prática
- Preencha config.ini em python_tools/config.ini e php_app/includes/config.php com suas credenciais.
- Rode os scripts sempre dentro de python_tools (para caminhos relativos funcionarem).
