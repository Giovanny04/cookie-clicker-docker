from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time


class CookieClicker:
    def __init__(self):
        self.SITE_LINK = "https://orteil.dashnet.org/cookieclicker/"

        options = webdriver.ChromeOptions()

        options.binary_location = "/usr/bin/chromium"

        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        service = Service("/usr/bin/chromedriver")

        self.driver = webdriver.Chrome(
            service=service,
            options=options
        )

    def abrir_site(self):
        print("Abrindo Cookie Clicker...")
        self.driver.get(self.SITE_LINK)
        time.sleep(5)

    def fechar(self):
        self.driver.quit()


if __name__ == "__main__":
    bot = CookieClicker()

    try:
        bot.abrir_site()
        print("Site aberto com sucesso!")

    finally:
        bot.fechar()