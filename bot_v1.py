import time

from selenium import webdriver
from selenium.webdriver.common.by import By


class Bot:
    def __init__(self, url: str = "https://www.youtube.com/@JOAOPSX") -> None:
        self.driver: webdriver.Chrome = webdriver.Chrome()
        self.start(url)

    def start(self, url: str = "https://www.youtube.com/@JOAOPSX") -> None:
        self.driver.get(url)
        self.driver.maximize_window()
        time.sleep(2)

    def get_position_by_text(self, name: str) -> webdriver.remote.webelement.WebElement:
        return self.driver.find_element(By.XPATH, f"//*[text()='{name}']")

    def click_by_text(self, name: str) -> None:
        element = self.get_position_by_text(name)
        element.click()

    def click_first_video(self) -> None:
        video = self.driver.find_elements(By.ID, "video-title-link")[0]
        video.click()

    def play_video(self) -> None:
        try:
            # Seleciona a tag de vídeo do HTML5
            video_element = self.driver.find_element(By.TAG_NAME, "video")

            # 1. Tenta forçar o play
            self.driver.execute_script("arguments[0].play();", video_element)

            # 2. Caso o YouTube bloqueie o som por padrão, retira o mudo:
            self.driver.execute_script("arguments[0].muted = false;", video_element)

            print("Vídeo colocado em reprodução!")
        except Exception as e:
            print(f"Não foi possível controlar a reprodução: {e}")

    def run(self):
        self.click_by_text("Vídeos")
        time.sleep(5)
        self.click_first_video()
        time.sleep(10)


if __name__ == "__main__":
    bot = Bot()
    bot.run()
