import os, configparser, datetime
import mysql.connector
import openpyxl

cfg = configparser.ConfigParser()
cfg.read('config.ini')

cnx = mysql.connector.connect(
    host=cfg['mysql']['host'],
    user=cfg['mysql']['user'],
    password=cfg['mysql']['password'],
    database=cfg['mysql']['database'],
)
cur = cnx.cursor(dictionary=True)
cur.execute("""
SELECT f.id, c.nome, c.telefone, c.email, f.valor, f.vencimento, f.status, f.descricao
FROM faturas f JOIN clientes c ON c.id = f.cliente_id
ORDER BY f.id
""")
rows = cur.fetchall()
cur.close(); cnx.close()

os.makedirs(cfg['paths']['export_dir'], exist_ok=True)
xlsx_path = os.path.join(cfg['paths']['export_dir'], 'faturas_export.xlsx')

wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Faturas'
ws.append(['id','nome','telefone','email','valor','vencimento','status','descricao','pdf_path','envio_whatsapp','envio_email'])
for r in rows:
    ws.append([
        r['id'], r['nome'], r['telefone'], r['email'],
        float(r['valor']), str(r['vencimento']), r['status'], r['descricao'],
        '', '', ''
    ])
wb.save(xlsx_path)
print('Exportado:', xlsx_path)
