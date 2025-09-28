import time, os
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

excel_path = os.path.join('data','clientes.xlsx')
wb = openpyxl.load_workbook(excel_path)
ws = wb.active

opts = Options()
opts.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=opts)
driver.get("http://localhost/php_app/public/clientes_new.php")

for i, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
    nome, telefone, email, documento = row
    # preenche
    driver.find_element(By.NAME, "nome").clear()
    driver.find_element(By.NAME, "nome").send_keys(str(nome))

    driver.find_element(By.NAME, "telefone").clear()
    driver.find_element(By.NAME, "telefone").send_keys(str(telefone or ""))

    driver.find_element(By.NAME, "email").clear()
    driver.find_element(By.NAME, "email").send_keys(str(email or ""))

    driver.find_element(By.NAME, "documento").clear()
    driver.find_element(By.NAME, "documento").send_keys(str(documento or ""))

    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(1)  # aguarda redirect
    driver.get("http://localhost/php_app/public/clientes_new.php")
    time.sleep(0.5)

print("RPA finalizado.")
