from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from botcity.web import WebBot, Browser


class YouTubeBot(WebBot):
    def action(self, execution=None):
        # Configuração do browser
        self.browser = Browser.CHROME
        self.headless = False

        # Abre o vídeo direto
        url = "https://www.youtube.com/watch?v=UdmAiWIyG7I"
        self.browse(url)

        wait = WebDriverWait(self.driver, 20)

        # 🎯 Título
        title = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "h1 yt-formatted-string"))
        ).text

        # 🎯 Canal
        channel = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#channel-name a"))
        ).text

        # 🎯 Views
        try:
            views = wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, "//span[contains(text(),'views')]")
                )
            ).text
        except Exception:
            views = "Não encontrado"

        # 🎯 Likes (instável)
        try:
            likes = wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, "(//button[contains(@aria-label,'like')])[1]")
                )
            ).text
        except Exception:
            likes = "Não encontrado"

        # 🎯 Inscritos
        try:
            subscribers = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "#owner-sub-count"))
            ).text
        except Exception:
            subscribers = "Não encontrado"

        data = {
            "titulo": title,
            "canal": channel,
            "views": views,
            "likes": likes,
            "inscritos": subscribers,
        }

        print(data)

    def not_found(self, label):
        print(f"Elemento não encontrado: {label}")


if __name__ == "__main__":
    bot = YouTubeBot()
    bot.run()
