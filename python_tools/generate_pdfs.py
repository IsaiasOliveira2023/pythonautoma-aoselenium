import os, configparser
import openpyxl
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
import qrcode

cfg = configparser.ConfigParser()
cfg.read('config.ini')

export_file = os.path.join(cfg['paths']['export_dir'], 'faturas_export.xlsx')
pdf_dir = cfg['paths']['pdf_dir']
os.makedirs(pdf_dir, exist_ok=True)

wb = openpyxl.load_workbook(export_file)
ws = wb.active

# find column indexes
headers = {cell.value: idx for idx, cell in enumerate(ws[1], start=1)}

for row in ws.iter_rows(min_row=2, values_only=False):
    id_ = row[headers['id']-1].value
    nome = row[headers['nome']-1].value
    valor = row[headers['valor']-1].value
    venc = row[headers['vencimento']-1].value

    # QR content simples (pode ser link de pagamento real, se tiver)
    qr_text = f"Fatura {id_} - {nome} - R$ {valor} - vence {venc}"
    qr_img = qrcode.make(qr_text)
    qr_path = os.path.join(pdf_dir, f"qr_{id_}.png")
    qr_img.save(qr_path)

    pdf_path = os.path.join(pdf_dir, f"fatura_{id_}.pdf")
    c = canvas.Canvas(pdf_path, pagesize=A4)

    w, h = A4
    c.setFont("Helvetica-Bold", 18)
    c.drawString(30*mm, h - 30*mm, "Fatura")
    c.setFont("Helvetica", 12)
    c.drawString(30*mm, h - 45*mm, f"Nome: {nome}")
    c.drawString(30*mm, h - 55*mm, f"Valor: R$ {valor}")
    c.drawString(30*mm, h - 65*mm, f"Vencimento: {venc}")

    c.drawImage(qr_path, 30*mm, h - 120*mm, width=50*mm, height=50*mm)
    c.setFont("Helvetica-Oblique", 9)
    c.drawString(30*mm, h - 125*mm, "Escaneie o QR para facilitar o pagamento.")

    c.showPage()
    c.save()

    # escreve o caminho no Excel
    row[headers['pdf_path']-1].value = pdf_path

wb.save(export_file)
print("PDFs gerados e anotados na planilha:", export_file)
