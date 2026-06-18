from selenium.webdriver.common.by import By

from desafio_qa.pages.base_page import BasePage


class NavigationPage(BasePage):
    CATEGORY_PATHS = {
        "Elements": "elements",
        "Forms": "forms",
        "Alerts, Frame & Windows": "alertsWindows",
        "Widgets": "widgets",
        "Interactions": "interaction",
    }
    CARD_BY_NAME = (
        By.XPATH,
        "//div[contains(@class, 'category-cards')]"
        "//div[contains(concat(' ', normalize-space(@class), ' '), "
        "' top-card ') and .//h5[normalize-space()='{name}']]",
    )
    MENU_ITEM_BY_NAME = (
        By.XPATH,
        "//div[contains(@class, 'element-list') "
        "and contains(@class, 'show')]"
        "//span[normalize-space()='{name}']",
    )

    def open_component(
        self,
        category: str,
        menu_item: str,
        expected_path: str,
    ) -> None:
        try:
            category_path = self.CATEGORY_PATHS[category]
        except KeyError as error:
            raise ValueError(
                f"Categoria DemoQA nao mapeada: {category!r}"
            ) from error

        self.open("/")
        card_locator = (
            self.CARD_BY_NAME[0],
            self.CARD_BY_NAME[1].format(name=category),
        )
        self.click(card_locator)
        self.wait.until(
            lambda driver: category_path in (driver.current_url or "")
        )
        self.remove_ads()

        menu_locator = (
            self.MENU_ITEM_BY_NAME[0],
            self.MENU_ITEM_BY_NAME[1].format(name=menu_item),
        )
        self.click(menu_locator)
        self.wait.until(
            lambda driver: expected_path in (driver.current_url or "")
        )
        self.remove_ads()
