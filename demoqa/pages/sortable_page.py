from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

from desafio_qa.pages.base_page import BasePage
from desafio_qa.pages.navigation_page import NavigationPage


class SortablePage(BasePage):
    LIST_ITEMS = (By.CSS_SELECTOR, "#demo-tabpane-list .list-group-item")

    def open_sortable(self) -> None:
        NavigationPage(self.driver).open_component(
            "Interactions",
            "Sortable",
            "sortable",
        )

    def items(self) -> list[str]:
        return [item.text.strip() for item in self.find_all(self.LIST_ITEMS)]

    def sort_items(self, expected_order: list[str]) -> None:
        for index, label in enumerate(expected_order):
            self._move_item_to_position(label, index)
            self.wait.until(
                lambda _: self.items()[index] == label
            )

    def _move_item_to_position(
        self,
        label: str,
        target_index: int,
    ) -> None:
        elements = self.find_all(self.LIST_ITEMS)
        source = next(item for item in elements if item.text.strip() == label)
        target = elements[target_index]

        if source == target:
            return

        ActionChains(self.driver) \
            .click_and_hold(source) \
            .move_to_element(target) \
            .pause(0.2) \
            .release() \
            .perform()
