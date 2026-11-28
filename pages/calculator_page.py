from typing import List
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CalculatorPage(BasePage):
    URL = "https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"

    _FIRST_NUMBER_INPUT = (By.CSS_SELECTOR, 'input[ng-model="a"]')
    _SECOND_NUMBER_INPUT = (By.CSS_SELECTOR, 'input[ng-model="b"]')
    _OPERATION_SELECT = (By.CSS_SELECTOR, 'select[ng-model="operation"]')

    _INC_FIRST_BTN = (By.CSS_SELECTOR, 'button[ng-click="inca()"]')
    _DEC_FIRST_BTN = (By.CSS_SELECTOR, 'button[ng-click="deca()"]')
    _INC_SECOND_BTN = (By.CSS_SELECTOR, 'button[ng-click="incb()"]')
    _DEC_SECOND_BTN = (By.CSS_SELECTOR, 'button[ng-click="decb()"]')

    _RESULT_TEXT = (By.CSS_SELECTOR, "b.result")

    def open(self) -> "CalculatorPage":
        self._open(self.URL)
        self._find(self._FIRST_NUMBER_INPUT)
        return self

    def enter_first_number(self, num: object) -> None:
        self._type(self._FIRST_NUMBER_INPUT, num)

    def enter_second_number(self, num: object) -> None:
        self._type(self._SECOND_NUMBER_INPUT, num)

    def clear_first_number(self) -> None:
        self._clear(self._FIRST_NUMBER_INPUT)

    def clear_second_number(self) -> None:
        self._clear(self._SECOND_NUMBER_INPUT)

    def increment_first(self, times: int = 1) -> None:
        for _ in range(times):
            self._click(self._INC_FIRST_BTN)

    def decrement_first(self, times: int = 1) -> None:
        for _ in range(times):
            self._click(self._DEC_FIRST_BTN)

    def increment_second(self, times: int = 1) -> None:
        for _ in range(times):
            self._click(self._INC_SECOND_BTN)

    def decrement_second(self, times: int = 1) -> None:
        for _ in range(times):
            self._click(self._DEC_SECOND_BTN)

    def get_available_operations(self) -> List[str]:
        return self._get_select_values(self._OPERATION_SELECT)

    def select_operation(self, op: str) -> None:
        available = self.get_available_operations()
        if op not in available:
            raise ValueError(f"Операция '{op}' не поддерживается (доступны: {available})")
        self._select_by_value(self._OPERATION_SELECT, op)

    def calculate(self, first: object, second: object, op: str) -> str:
        self.enter_first_number(first)
        self.enter_second_number(second)
        self.select_operation(op)
        return self.get_result_text()

    def get_result_text(self) -> str:
        return self._get_text(self._RESULT_TEXT)

    def get_result_value(self) -> str:
        full_text = self.get_result_text()
        if "=" in full_text:
            return full_text.split("=", 1)[1].strip()
        return full_text
