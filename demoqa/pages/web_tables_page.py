from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from desafio_qa.pages.base_page import BasePage
from desafio_qa.pages.navigation_page import NavigationPage
from desafio_qa.support.config import Config
from desafio_qa.support.data_factory import Employee


class WebTablesPage(BasePage):
    ADD = (By.ID, "addNewRecordButton")
    FIRST_NAME = (By.ID, "firstName")
    LAST_NAME = (By.ID, "lastName")
    EMAIL = (By.ID, "userEmail")
    AGE = (By.ID, "age")
    SALARY = (By.ID, "salary")
    DEPARTMENT = (By.ID, "department")
    SUBMIT = (By.ID, "submit")
    SEARCH = (By.ID, "searchBox")
    MODAL = (By.ID, "registration-form-modal")
    TABLE = (By.CSS_SELECTOR, ".ReactTable")
    EDIT = (By.CSS_SELECTOR, "span[title='Edit']")
    DELETE = (By.CSS_SELECTOR, "span[title='Delete']")

    def open_web_tables(self) -> None:
        NavigationPage(self.driver).open_component(
            "Elements",
            "Web Tables",
            "webtables",
        )

    def _fill_modal(self, employee: Employee) -> None:
        self.type(self.FIRST_NAME, employee.first_name)
        self.type(self.LAST_NAME, employee.last_name)
        self.type(self.EMAIL, employee.email)
        self.type(self.AGE, employee.age)
        self.type(self.SALARY, employee.salary)
        self.type(self.DEPARTMENT, employee.department)

    def add_employee(self, employee: Employee) -> None:
        self.click(self.ADD)
        self._fill_modal(employee)
        self.click(self.SUBMIT)
        self.wait.until(EC.invisibility_of_element_located(self.MODAL))

    def search(self, value: str) -> None:
        search_input = self.find(self.SEARCH)
        search_input.click()
        search_input.send_keys(Keys.CONTROL, "a")
        search_input.send_keys(Keys.BACKSPACE)
        search_input.send_keys(value)
        self.wait.until(
            lambda driver: driver.find_element(
                *self.SEARCH
            ).get_attribute("value") == value
        )

    def clear_search(self) -> None:
        self.search("")

    def _table_text(self) -> str:
        tables = self.driver.find_elements(*self.TABLE)
        for table in tables:
            if table.is_displayed() and table.text.strip():
                return table.text
        return self.driver.find_element(By.TAG_NAME, "body").text

    def filtered_table_contains(
        self,
        value: str,
        *,
        clear_after: bool = True,
        timeout: float | None = None,
    ) -> bool:
        expected = value.strip().casefold()
        self.search(value)
        wait = WebDriverWait(
            self.driver,
            timeout or Config.DEFAULT_TIMEOUT,
        )
        try:
            wait.until(
                lambda _: expected in self._table_text().casefold()
            )
            return True
        except TimeoutException:
            return False
        finally:
            if clear_after:
                self.clear_search()

    def filtered_table_absent(
        self,
        value: str,
        timeout: float = 3,
    ) -> bool:
        expected = value.strip().casefold()
        self.search(value)
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda _: expected not in self._table_text().casefold()
            )
            return True
        except TimeoutException:
            return False
        finally:
            self.clear_search()

    def _click_filtered_action(self, locator: tuple[str, str]) -> None:
        buttons = [
            button
            for button in self.driver.find_elements(*locator)
            if button.is_displayed()
        ]
        if len(buttons) != 1:
            raise LookupError(
                "Esperado um unico botao de acao, "
                f"encontrados: {len(buttons)}"
            )
        self.scroll_to(buttons[0])
        buttons[0].click()

    def edit_employee(
        self,
        current_email: str,
        employee: Employee,
    ) -> None:
        if not self.filtered_table_contains(
            current_email,
            clear_after=False,
        ):
            raise LookupError(
                f"Registro nao encontrado para edicao: {current_email}"
            )
        self._click_filtered_action(self.EDIT)
        self.wait.until(EC.visibility_of_element_located(self.MODAL))
        self._fill_modal(employee)
        self.click(self.SUBMIT)
        self.wait.until(EC.invisibility_of_element_located(self.MODAL))
        self.clear_search()

    def delete_employee(self, email: str) -> None:
        if not self.filtered_table_contains(
            email,
            clear_after=False,
        ):
            raise LookupError(
                f"Registro nao encontrado para exclusao: {email}"
            )
        self._click_filtered_action(self.DELETE)
        self.wait.until(
            lambda _: email.casefold()
            not in self._table_text().casefold()
        )
        self.clear_search()

    def row_contains(
        self,
        email: str,
        *expected_values: str,
    ) -> bool:
        self.search(email)
        expected = (email, *expected_values)
        try:
            self.wait.until(
                lambda _: all(
                    value.casefold() in self._table_text().casefold()
                    for value in expected
                )
            )
            return True
        except TimeoutException:
            return False
        finally:
            self.clear_search()

    def delete_employees_by_prefix(self, prefix: str) -> bool:
        if not self.filtered_table_contains(
            prefix,
            clear_after=False,
        ):
            raise LookupError(
                f"Nenhum registro encontrado para o prefixo: {prefix}"
            )

        while True:
            buttons = [
                button
                for button in self.driver.find_elements(*self.DELETE)
                if button.is_displayed()
            ]
            if not buttons:
                break

            button = buttons[0]
            self.driver.execute_script("arguments[0].click();", button)
            self.wait.until(EC.staleness_of(button))

        deleted = prefix.casefold() not in self._table_text().casefold()
        self.clear_search()
        return deleted
