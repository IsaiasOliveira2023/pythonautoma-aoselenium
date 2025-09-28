import time, os, configparser
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys

cfg = configparser.ConfigParser()
cfg.read('config.ini')

export_file = os.path.join(cfg['paths']['export_dir'], 'faturas_export.xlsx')
wb = openpyxl.load_workbook(export_file)
ws = wb.active
headers = {cell.value: idx for idx, cell in enumerate(ws[1], start=1)}

opts = Options()
opts.add_experimental_option("detach", True)  # mantém o navegador aberto se desejar
driver = webdriver.Chrome(options=opts)
driver.get("https://web.whatsapp.com/")
print("Escaneie o QR Code do WhatsApp Web e pressione Enter aqui...")
input()

template = cfg['whatsapp']['message_template']

for r in ws.iter_rows(min_row=2, values_only=False):
    nome = r[headers['nome']-1].value
    telefone = r[headers['telefone']-1].value
    id_ = r[headers['id']-1].value
    valor = r[headers['valor']-1].value
    venc = r[headers['vencimento']-1].value
    pdf_path = r[headers['pdf_path']-1].value

    if not telefone:
        continue

    msg = template.format(nome=nome, id=id_, valor=valor, vencimento=venc)
    # abre chat por URL (formato: https://wa.me/55DDDNÚMERO)
    tel_digits = ''.join(ch for ch in str(telefone) if ch.isdigit())
    driver.get(f"https://wa.me/{tel_digits}")
    time.sleep(3)
    try:
        btn = driver.find_element(By.XPATH, "//a[contains(@href,'send?phone')]")
        btn.click()
        time.sleep(5)
        # caixa de mensagem
        box = driver.switch_to.active_element
        box.send_keys(msg)
        box.send_keys(Keys.ENTER)
        time.sleep(2)
        r[headers['envio_whatsapp']-1].value = "OK"
    except Exception as e:
        print("Falha WhatsApp:", nome, telefone, e)
        r[headers['envio_whatsapp']-1].value = f"ERRO: {e}"

wb.save(export_file)
print("Envios via WhatsApp finalizados.")
