from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from desafio_qa.pages.base_page import BasePage
from desafio_qa.pages.navigation_page import NavigationPage
from desafio_qa.support.config import Config


class ProgressBarPage(BasePage):
    START_STOP = (By.ID, "startStopButton")
    RESET = (By.ID, "resetButton")
    PROGRESS = (By.CSS_SELECTOR, "[role='progressbar']")

    def open_progress_bar(self) -> None:
        NavigationPage(self.driver).open_component(
            "Widgets",
            "Progress Bar",
            "progress-bar",
        )

    def start_or_stop(self) -> None:
        self.click(self.START_STOP)

    def current_value(self) -> int:
        value = self.find(self.PROGRESS).get_attribute("aria-valuenow")
        return int(value or "0")

    def stop_before_or_at(self, limit: int) -> int:
        self.start_or_stop()
        WebDriverWait(
            self.driver,
            Config.DEFAULT_TIMEOUT,
            poll_frequency=0.02,
        ).until(lambda _: self.current_value() > 0)
        self.start_or_stop()
        self.wait.until(
            lambda _: self.find(self.START_STOP).text.strip() == "Start"
        )
        return self.current_value()

    def complete_and_reset(self) -> None:
        self.start_or_stop()
        self.wait.until(lambda _: self.current_value() == 100)
        self.wait.until(EC.element_to_be_clickable(self.RESET))
        self.click(self.RESET)
        self.wait.until(lambda _: self.current_value() == 0)
