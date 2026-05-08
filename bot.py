from botcity.web import WebBot, Browser, By
from botcity.maestro import *
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class YouTubeScraperBot(WebBot):
    def __init__(self):
        super().__init__()
        self.browser = Browser.CHROME
        self.driver_path = ChromeDriverManager().install()

    def action(self, execution=None):
        maestro = BotMaestroSDK.from_sys_args()

        url_alvo = execution.parameters.get("url_video")
        if not url_alvo:
            url_alvo = "https://www.youtube.com/watch?v=UdmAiWIyG7I"

        wait = WebDriverWait(self.driver, 20)

        try:
            self.browse(url_alvo)

            try:
                wait.until(
                    EC.presence_of_element_located(
                        (
                            By.XPATH,
                            "//h1[contains(@class, 'ytd-watch-metadata')] | //div[@id='title']//yt-formatted-string",
                        )
                    )
                )
            except:
                pass

            self.wait(3000)

            try:
                element_titulo = self.driver.find_element(
                    By.XPATH,
                    "//h1[contains(@class, 'ytd-watch-metadata')]//yt-formatted-string | //div[@id='title']//yt-formatted-string | //yt-formatted-string[@class='style-scope ytd-watch-metadata']",
                )
                titulo = element_titulo.text
            except:
                titulo = "Não encontrado"

            try:
                element_canal = self.driver.find_element(
                    By.CSS_SELECTOR, "ytd-channel-name yt-formatted-string#text a"
                )
                canal = element_canal.text
            except:
                canal = "Não encontrado"

            try:
                inscritos = self.driver.find_element(By.ID, "owner-sub-count").text
            except:
                inscritos = "Não encontrado"

            views = self.driver.execute_script(
                "return document.querySelector('span.view-count, .view-count, #info-text span')?.innerText"
            )

            if not views:
                try:
                    views_el = self.driver.find_element(
                        By.XPATH,
                        "//div[@id='info']//span[contains(text(), 'visualizações') or contains(text(), 'views')]",
                    )
                    views = views_el.text
                except:
                    views = "Não encontrado"

            resultado = {
                "titulo": titulo,
                "canal": canal,
                "inscritos": inscritos,
                "views": views,
            }

            print(resultado)

            maestro.finish_task(
                task_id=execution.task_id,
                status=AutomationTaskFinishStatus.SUCCESS,
                message=f"Sucesso: {titulo}",
            )

        except Exception as e:
            maestro.finish_task(
                task_id=execution.task_id,
                status=AutomationTaskFinishStatus.FAILED,
                message=f"Erro: {str(e)}",
            )
        finally:
            self.stop_browser()


if __name__ == "__main__":
    maestro = BotMaestroSDK.from_sys_args()
    execution = maestro.get_execution()
    bot = YouTubeScraperBot()
    bot.action(execution)
