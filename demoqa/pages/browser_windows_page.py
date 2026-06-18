from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from desafio_qa.pages.base_page import BasePage
from desafio_qa.pages.navigation_page import NavigationPage


class BrowserWindowsPage(BasePage):
    NEW_WINDOW = (By.ID, "windowButton")
    SAMPLE_TEXT = (By.ID, "sampleHeading")

    def open_browser_windows(self) -> None:
        NavigationPage(self.driver).open_component(
            "Alerts, Frame & Windows",
            "Browser Windows",
            "browser-windows",
        )

    def open_new_window(self) -> str:
        original = self.driver.current_window_handle
        handles_before = self.driver.window_handles
        self.click(self.NEW_WINDOW)
        self.wait.until(EC.new_window_is_opened(handles_before))

        for handle in self.driver.window_handles:
            if handle != original:
                self.driver.switch_to.window(handle)
                return original

        raise AssertionError("Nova janela nao foi aberta.")

    def sample_message(self) -> str:
        return self.text_of(self.SAMPLE_TEXT)

    def close_current_and_return(self, original_handle: str) -> None:
        self.driver.close()
        self.wait.until(EC.number_of_windows_to_be(1))
        self.driver.switch_to.window(original_handle)
