from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions

from desafio_qa.support.config import Config


class DriverFactory:
    @staticmethod
    def create() -> webdriver.Chrome:
        if Config.BROWSER != "chrome":
            raise ValueError("Este projeto foi preparado para execucao em Chrome.")

        options = ChromeOptions()
        options.add_argument(f"--window-size={Config.WINDOW_SIZE}")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-popup-blocking")
        options.add_argument("--disable-search-engine-choice-screen")
        options.add_argument("--log-level=3")

        if Config.HEADLESS:
            options.add_argument("--headless=new")

        return webdriver.Chrome(options=options)
