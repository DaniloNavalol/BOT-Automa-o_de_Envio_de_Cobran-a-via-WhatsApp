
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
from random import randint


caminho_arquivo = r"C:\Users\Cliente\Documents\Bot_Cobra\Nome_da_Planilha.xlsx"


workbook = openpyxl.load_workbook(caminho_arquivo)
pagina_clientes = workbook['Sheet1']


options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")  
# options.add_argument("--headless=new")  
driver = webdriver.Chrome(options=options)
driver.get('https://web.whatsapp.com/')

print("Escaneie o QR code no WhatsApp Web. Você tem 70 segundos...")
sleep(70)  

wait = WebDriverWait(driver, 20)


for linha in pagina_clientes.iter_rows(min_row=2):
    if len(linha) < 8:  
        continue

    nome = linha[1].value       # Coluna B
    telefone = linha[7].value   # Coluna H
    vencimento = linha[6].value # Coluna G

    if not nome or not telefone or not vencimento:
        continue

   
    vencimento_formatado = vencimento.strftime('%d/%m/%Y') if hasattr(vencimento, 'strftime') else str(vencimento)

    
    telefone = ''.join(filter(str.isdigit, str(telefone)))

    mensagem = f"Olá {nome}, sua mensalidade vence no dia {vencimento_formatado}. Deixe sua mensalidade em dia."

    
    url = f"https://web.whatsapp.com/send?phone={telefone}"
    driver.get(url)

    try:
        
        caixa_texto = wait.until(
            EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]'))
        )
        sleep(1)  
        caixa_texto.click()
        caixa_texto.send_keys(mensagem)
        caixa_texto.send_keys(Keys.ENTER)  
        print(f"Mensagem enviada para {nome} ({telefone})")
    except:
        print(f"Não foi possível enviar para {nome} ({telefone})")

    
    sleep(randint(2,5))


print("Todas as mensagens foram enviadas!")
driver.quit()
