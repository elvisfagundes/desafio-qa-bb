from typing import TypeAlias

from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from desafio_qa.support.config import Config

Locator: TypeAlias = tuple[str, str]


class BasePage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.DEFAULT_TIMEOUT)

    def open(self, path: str = "") -> None:
        base_url = Config.FRONT_BASE_URL.rstrip("/")
        self.driver.get(f"{base_url}/{path.lstrip('/')}")
        self.remove_ads()

    def find(self, locator: Locator) -> WebElement:
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def find_all(self, locator: Locator) -> list[WebElement]:
        return self.driver.find_elements(*locator)

    def click(self, locator: Locator) -> None:
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.scroll_to(element)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.remove_ads()
            element = self.wait.until(EC.element_to_be_clickable(locator))
            self.driver.execute_script("arguments[0].click();", element)

    def type(
        self,
        locator: Locator,
        text: str,
        clear: bool = True,
    ) -> None:
        element = self.find(locator)
        self.scroll_to(element)
        if clear:
            element.send_keys(Keys.CONTROL, "a")
            element.send_keys(Keys.BACKSPACE)
        element.send_keys(text)

    def text_of(self, locator: Locator) -> str:
        return self.find(locator).text.strip()

    def scroll_to(self, element: WebElement) -> None:
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element,
        )

    def remove_ads(self) -> None:
        self.driver.execute_script(
            """
            const selectors = [
              '#fixedban',
              'footer',
              'iframe[id^="google_ads"]',
              'iframe[title*="ad"]'
            ];
            selectors.forEach(selector => {
              document.querySelectorAll(selector).forEach(el => el.remove());
            });
            """
        )
