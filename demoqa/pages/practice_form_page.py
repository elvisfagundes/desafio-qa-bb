from pathlib import Path

from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from desafio_qa.pages.base_page import BasePage, Locator
from desafio_qa.pages.navigation_page import NavigationPage
from desafio_qa.support.data_factory import Student


class PracticeFormPage(BasePage):
    FIRST_NAME = (By.ID, "firstName")
    LAST_NAME = (By.ID, "lastName")
    EMAIL = (By.ID, "userEmail")
    MOBILE = (By.ID, "userNumber")
    DATE_OF_BIRTH = (By.ID, "dateOfBirthInput")
    SUBJECTS = (By.ID, "subjectsInput")
    CURRENT_ADDRESS = (By.ID, "currentAddress")
    UPLOAD = (By.ID, "uploadPicture")
    STATE = (By.ID, "react-select-3-input")
    CITY = (By.ID, "react-select-4-input")
    STATE_CONTAINER = (By.ID, "state")
    CITY_CONTAINER = (By.ID, "city")
    SUBMIT = (By.ID, "submit")
    MODAL_TITLE = (By.ID, "example-modal-sizes-title-lg")
    MODAL_ROWS = (By.CSS_SELECTOR, ".modal-body tbody tr")
    CLOSE_MODAL = (By.ID, "closeLargeModal")

    GENDER_IDS = {
        "Male": "gender-radio-1",
        "Female": "gender-radio-2",
        "Other": "gender-radio-3",
    }
    HOBBY_IDS = {
        "Sports": "hobbies-checkbox-1",
        "Reading": "hobbies-checkbox-2",
        "Music": "hobbies-checkbox-3",
    }

    def open_practice_form(self) -> None:
        NavigationPage(self.driver).open_component(
            "Forms",
            "Practice Form",
            "automation-practice-form",
        )

    def _select_labeled_input(
        self,
        value: str,
        options: dict[str, str],
    ) -> None:
        try:
            input_id = options[value]
        except KeyError as error:
            allowed = ", ".join(options)
            raise ValueError(
                f"Opcao invalida: {value!r}. Valores permitidos: {allowed}"
            ) from error

        input_locator = (By.ID, input_id)
        label_locator = (By.CSS_SELECTOR, f"label[for='{input_id}']")
        label = self.find(label_locator)
        self.scroll_to(label)

        try:
            label.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", label)

        self.wait.until(EC.element_located_to_be_selected(input_locator))

    def select_date_of_birth(
        self,
        day: int,
        month: str,
        year: int,
    ) -> None:
        self.click(self.DATE_OF_BIRTH)

        Select(
            self.wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, ".react-datepicker__year-select")
                )
            )
        ).select_by_visible_text(str(year))

        Select(
            self.wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, ".react-datepicker__month-select")
                )
            )
        ).select_by_visible_text(month)

        day_locator = (
            By.CSS_SELECTOR,
            (
                f".react-datepicker__day--{day:03d}"
                ":not(.react-datepicker__day--outside-month)"
            ),
        )
        self.click(day_locator)

        expected_value = f"{day:02d} {month[:3]} {year}"
        self.wait.until(
            lambda driver: driver.find_element(
                *self.DATE_OF_BIRTH
            ).get_attribute("value") == expected_value
        )

    def select_subject(self, subject: str) -> None:
        subject_input = self.find(self.SUBJECTS)
        subject_input.send_keys(subject)

        option_locator = (
            By.XPATH,
            (
                "//*[starts-with(@id, 'react-select-2-option-') "
                f"and normalize-space()='{subject}']"
            ),
        )
        self.click(option_locator)

        selected_subjects = (
            By.CSS_SELECTOR,
            ".subjects-auto-complete__multi-value__label",
        )
        self.wait.until(
            lambda driver: subject.casefold()
            in {
                element.text.strip().casefold()
                for element in driver.find_elements(*selected_subjects)
            }
        )

    def _select_react_option(
        self,
        container_locator: Locator,
        input_locator: Locator,
        option_prefix: str,
        value: str,
    ) -> None:
        input_element = self.find(input_locator)
        self.scroll_to(input_element)
        self.driver.execute_script("arguments[0].focus();", input_element)
        input_element.send_keys(value)

        option_locator = (
            By.XPATH,
            (
                f"//*[starts-with(@id, '{option_prefix}') "
                f"and normalize-space()='{value}']"
            ),
        )
        option = self.find(option_locator)
        self.driver.execute_script("arguments[0].click();", option)

        self.wait.until(
            lambda driver: value.casefold()
            in driver.find_element(
                *container_locator
            ).text.casefold()
        )

    def select_state_and_city(self, state: str, city: str) -> None:
        self._select_react_option(
            self.STATE_CONTAINER,
            self.STATE,
            "react-select-3-option-",
            state,
        )
        self.wait.until(EC.visibility_of_element_located(self.CITY))
        self._select_react_option(
            self.CITY_CONTAINER,
            self.CITY,
            "react-select-4-option-",
            city,
        )

    def fill_form(self, student: Student) -> None:
        self.type(self.FIRST_NAME, student.first_name)
        self.type(self.LAST_NAME, student.last_name)
        self.type(self.EMAIL, student.email)
        self._select_labeled_input(student.gender, self.GENDER_IDS)
        self.type(self.MOBILE, student.mobile)
        self.select_date_of_birth(
            student.birth_day,
            student.birth_month,
            student.birth_year,
        )
        self.select_subject(student.subject)
        self._select_labeled_input(student.hobby, self.HOBBY_IDS)
        self.type(self.CURRENT_ADDRESS, student.address)
        self.select_state_and_city(student.state, student.city)

    def upload_picture(self, upload_file: Path) -> None:
        if not upload_file.is_file():
            raise FileNotFoundError(
                f"Arquivo de upload nao encontrado: {upload_file}"
            )
        self.driver.find_element(*self.UPLOAD).send_keys(
            str(upload_file.resolve())
        )

    def submit(self) -> None:
        self.click(self.SUBMIT)

    def modal_title(self) -> str:
        return self.text_of(self.MODAL_TITLE)

    def modal_values(self) -> dict[str, str]:
        values: dict[str, str] = {}
        for row in self.wait.until(
            EC.visibility_of_all_elements_located(self.MODAL_ROWS)
        ):
            cells = row.find_elements(By.TAG_NAME, "td")
            if len(cells) == 2:
                values[cells[0].text.strip()] = cells[1].text.strip()
        return values

    def close_modal(self) -> None:
        self.wait.until(EC.visibility_of_element_located(self.CLOSE_MODAL))
        self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
        self.wait.until(EC.invisibility_of_element_located(self.CLOSE_MODAL))

    def is_form_displayed(self) -> bool:
        return self.find(self.FIRST_NAME).is_displayed()
