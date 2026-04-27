from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class YouTubeScraper:
    def __init__(self):
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 20)

    def get_element_text(self, by, value):
        try:
            element = self.wait.until(EC.presence_of_element_located((by, value)))
            return element.text
        except Exception:
            return "Não encontrado"

    def get_element_by_script(self, script):
        try:
            element = self.driver.execute_script(script)
            return element.text if element else "Não encontrado"
        except Exception:
            return "Não encontrado"

    def scrape(self, url):
        self.driver.get(url)

        try:
            titulo = self.get_element_text(
                By.XPATH, "//h1[contains(@class, 'ytd-watch-metadata')]"
            )

            canal = self.get_element_text(
                By.CSS_SELECTOR, "ytd-channel-name yt-formatted-string#text a"
            )

            inscritos = self.get_element_text(By.ID, "owner-sub-count")

            views = self.get_element_by_script(
                "return document.querySelector('span.view-count, .view-count, #info-text span').innerText"
            )

            if not views:
                views_el = self.driver.find_element(
                    By.XPATH,
                    "//div[@id='info']//span[contains(text(), 'visualizações') or contains(text(), 'views')]",
                )
                views = views_el.text

            return {
                "titulo": titulo,
                "canal": canal,
                "inscritos": inscritos,
                "views": views,
            }
        except Exception as e:
            return f"Erro na extração: {e}"


if __name__ == "__main__":
    bot = YouTubeScraper()
    data = bot.scrape("https://www.youtube.com/watch?v=UdmAiWIyG7I")
    print(data)
