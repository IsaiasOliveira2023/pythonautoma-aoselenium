import smtplib, ssl, os, configparser, mimetypes
from email.message import EmailMessage
import openpyxl

cfg = configparser.ConfigParser()
cfg.read('config.ini')

export_file = os.path.join(cfg['paths']['export_dir'], 'faturas_export.xlsx')
wb = openpyxl.load_workbook(export_file)
ws = wb.active
headers = {cell.value: idx for idx, cell in enumerate(ws[1], start=1)}

smtp_host = cfg['email']['smtp_host']
smtp_port = int(cfg['email']['smtp_port'])
smtp_user = cfg['email']['smtp_user']
smtp_pass = cfg['email']['smtp_pass']
from_name = cfg['email'].get('from_name', 'Cobrancas')
from_addr = smtp_user

context = ssl.create_default_context()
with smtplib.SMTP(smtp_host, smtp_port) as server:
    server.starttls(context=context)
    server.login(smtp_user, smtp_pass)

    for r in ws.iter_rows(min_row=2, values_only=False):
        email_to = r[headers['email']-1].value
        if not email_to:
            continue
        nome = r[headers['nome']-1].value
        id_ = r[headers['id']-1].value
        valor = r[headers['valor']-1].value
        venc = r[headers['vencimento']-1].value
        pdf_path = r[headers['pdf_path']-1].value

        msg = EmailMessage()
        msg['Subject'] = f"Fatura #{id_} - vencimento {venc}"
        msg['From'] = f"{from_name} <{from_addr}>"
        msg['To'] = email_to
        body = f"Olá {nome},\n\nSegue sua fatura #{id_} no valor de R$ {valor}, com vencimento em {venc}.\nQualquer dúvida, estamos à disposição.\n\nAtt."
        msg.set_content(body)

        if pdf_path and os.path.exists(pdf_path):
            ctype, encoding = mimetypes.guess_type(pdf_path)
            maintype, subtype = (ctype or "application/pdf").split('/', 1)
            with open(pdf_path, 'rb') as fp:
                msg.add_attachment(fp.read(), maintype=maintype, subtype=subtype, filename=os.path.basename(pdf_path))

        server.send_message(msg)
        r[headers['envio_email']-1].value = "OK"

wb.save(export_file)
print("E-mails enviados e planilha atualizada.")
