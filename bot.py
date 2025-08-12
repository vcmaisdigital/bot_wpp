from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

# Configurar diretório do perfil Chrome
user_data_dir = os.path.abspath("./chrome_profile")

# Mensagem/enquete que será enviada
mensagem = "📊 Enquete: Você vai participar da aula amanhã?\n1️⃣ Sim\n2️⃣ Não\n3️⃣ Talvez"

# Link do grupo
grupo_link = "https://chat.whatsapp.com/FQWrowZnVZlHeemZJ2gY3Q"

# Inicia o navegador Chrome com opções personalizadas
options = webdriver.ChromeOptions()
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--disable-gpu')
options.add_argument(f'--user-data-dir={user_data_dir}')
options.add_experimental_option('excludeSwitches', ['enable-logging'])
options.add_experimental_option('detach', True)  # Mantém o Chrome aberto após o script terminar

try:
    service = Service()
    driver = webdriver.Chrome(service=service, options=options)
except Exception as e:
    print("Tentando método alternativo de inicialização...")
    options = webdriver.ChromeOptions()
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    driver = webdriver.Chrome(options=options)

# Abre o WhatsApp Web
try:
    driver.get("https://web.whatsapp.com")
    print("📌 Escaneie o QR Code no WhatsApp Web e pressione ENTER aqui...")
    time.sleep(5)  # Aumentado para 5 segundos para garantir que a página carregue
    input()
except Exception as e:
    print(f"Erro ao abrir o WhatsApp Web: {e}")
    driver.quit()
    exit(1)

# Função para enviar mensagem para o grupo
def enviar_mensagem_grupo(link_grupo, mensagem):
    try:
        print("Aguardando WhatsApp Web carregar...")
        time.sleep(10)  # Aguarda o WhatsApp Web carregar completamente
        
        # Primeiro, vamos para a página do WhatsApp Web
        if not driver.current_url.startswith("https://web.whatsapp.com"):
            driver.get("https://web.whatsapp.com")
            time.sleep(10)
        
        print("Convertendo link do grupo...")
        # Extrai o código do grupo do link
        codigo_grupo = link_grupo.split('/')[-1]
        
        # Usa a URL direta do grupo
        url_grupo = f"https://web.whatsapp.com/accept?code={codigo_grupo}"
        print(f"Acessando grupo via: {url_grupo}")
        
        # Navega para o grupo
        driver.get(url_grupo)
        time.sleep(15)  # Aguarda a página do grupo carregar
        
        print("Procurando campo de mensagem...")
        # Tenta diferentes seletores para o campo de mensagem
        seletores = [
            "//div[@contenteditable='true'][@data-tab='10']",
            "//div[@contenteditable='true'][@data-tab='6']",
            "//footer//div[@contenteditable='true']",
            "//*[@id='main']//footer//div[@contenteditable='true']"
        ]
        
        campo_mensagem = None
        for seletor in seletores:
            try:
                campo_mensagem = driver.find_element(By.XPATH, seletor)
                print(f"Campo encontrado com seletor: {seletor}")
                break
            except:
                continue
        
        if campo_mensagem:
            print("Enviando mensagem...")
            # Tenta diferentes métodos de envio
            try:
                # Método 1: Clique e digitação direta
                campo_mensagem.click()
                time.sleep(1)
                campo_mensagem.send_keys(mensagem)
                time.sleep(2)
                campo_mensagem.send_keys(Keys.ENTER)
            except:
                try:
                    # Método 2: JavaScript
                    driver.execute_script(f"arguments[0].innerHTML = '{mensagem}';", campo_mensagem)
                    time.sleep(1)
                    campo_mensagem.send_keys(Keys.ENTER)
                except:
                    # Método 3: Actions
                    actions = webdriver.ActionChains(driver)
                    actions.move_to_element(campo_mensagem)
                    actions.click()
                    actions.send_keys(mensagem)
                    actions.send_keys(Keys.ENTER)
                    actions.perform()
            
            print("✅ Mensagem enviada com sucesso!")
            time.sleep(3)
        else:
            print("❌ Campo de mensagem não encontrado!")
            
    except Exception as e:
        print(f"❌ Erro ao enviar mensagem: {str(e)}")
        print("Stack trace:", e.__traceback__)

print("Iniciando processo de envio...")
enviar_mensagem_grupo(grupo_link, mensagem)
print("Processo finalizado!")

print("🚀 Envio finalizado!")
driver.quit()
