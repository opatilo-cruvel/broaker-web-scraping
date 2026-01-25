from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time


class Login:

    def __init__(self, username, password):
        self.__username = username
        self.__password = password
        self.login_url = "https://www.homebroker.com/pt/sign-in"
        self.main_url = "https://www.homebroker.com/pt/invest"
        self.driver = None

    def logar(self):
        options = Options()

        # 🔹 Configurações essenciais para rodar no Linux/VPS
        options.add_argument("--headless=new")  # headless moderno
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")

        # 🔹 Logs de performance (para capturar WebSocket)
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})

        # 🔹 Inicializa o driver
        self.driver = webdriver.Chrome(options=options)

        # 🔹 Acessa a página principal
        self.driver.get(self.main_url)
        time.sleep(3)

        # 🔹 Faz login se necessário
        if "sign-in" in self.driver.current_url:
            print("🔐 Sessão expirada — fazendo login")
            self.driver.find_element(By.NAME, "username").send_keys(self.__username)
            self.driver.find_element(By.NAME, "password").send_keys(
                self.__password, Keys.ENTER
            )
            time.sleep(5)

        if "invest" not in self.driver.current_url:
            raise Exception("❌ Login falhou")

        print("✅ Login ativo")
        return self.driver
