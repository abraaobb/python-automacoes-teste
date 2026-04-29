import os

from botcity.web import Browser, WebBot
from webdriver_manager.chrome import ChromeDriverManager


class MeuRobo(WebBot):
    def __init__(self):
        super().__init__()
        self.browser = Browser.CHROME

        # 1. Obter o caminho completo do executável baixado
        driver_path = ChromeDriverManager().install()

        # 2. Atribuir o caminho completo do arquivo (não a pasta)
        self.driver_path = driver_path

    def run(self):
        # Agora o BotCity encontrará o executável no caminho exato
        self.browse("https://www.google.com")
        print("Bot iniciado com sucesso!")
        self.stop_browser()


if __name__ == "__main__":
    bot = MeuRobo()
    bot.run()
