import os

from botcity.web import Browser, By, WebBot
from webdriver_manager.chrome import ChromeDriverManager


class YouTubeScraperBot(WebBot):
    def __init__(self):
        super().__init__()
        self.browser = Browser.CHROME
        self.driver_path = ChromeDriverManager().install()

    def get_element_text(self, selector, by=By.CSS_SELECTOR):
        """Helper para buscar texto com tratamento de erro."""
        try:
            element = self.find_element(selector, by)
            return element.text
        except Exception:
            return "Não encontrado"

    def scrape(self, url):
        self.browse(url)
        # O BotCity tem um sistema de espera inteligente, mas
        # um pequeno delay ajuda a estabilizar o carregamento dinâmico
        self.wait(5000)

        try:
            # Título
            titulo = self.get_element_text(
                "//h1[contains(@class, 'ytd-watch-metadata')]", By.XPATH
            )

            # Canal
            canal = self.get_element_text(
                "ytd-channel-name yt-formatted-string#text a", By.CSS_SELECTOR
            )

            # Inscritos (usando get_attribute como antes)
            try:
                inscritos = self.find_element("owner-sub-count", By.ID).get_attribute(
                    "aria-label"
                )
            except:
                inscritos = "Não encontrado"

            # Views (usando o execute_script via driver da BotCity)
            views = (
                self.driver.execute_script(
                    "return document.querySelector('span.view-count, .view-count, #info-text span')?.innerText"
                )
                or "Não encontrado"
            )

            if views == "Não encontrado":
                try:
                    views_el = self.find_element(
                        "//div[@id='info']//span[contains(text(), 'visualizações')]",
                        By.XPATH,
                    )
                    views = views_el.text
                except:
                    pass

            return {
                "titulo": titulo,
                "canal": canal,
                "inscritos": inscritos,
                "views": views,
            }

        except Exception as e:
            return f"Erro na extração: {e}"
        finally:
            self.stop_browser()


if __name__ == "__main__":
    bot = YouTubeScraperBot()
    data = bot.scrape("https://www.youtube.com/watch?v=UdmAiWIyG7I")
    print(data)
