from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.keys import Keys
from typing import List, Tuple
import sys

Locator = Tuple[str, str]

class BasePage:
    def __init__(self, driver: WebDriver, timeout: int = 15):
        self._driver = driver
        self._wait = WebDriverWait(driver, timeout)

    def _open(self, url: str) -> None:
        self._driver.get(url)

    def _find(self, locator: Locator) -> WebElement:
        return self._wait.until(EC.visibility_of_element_located(locator))

    def _find_all(self, locator: Locator) -> List[WebElement]:
        return self._wait.until(EC.presence_of_all_elements_located(locator))

    def _click(self, locator: Locator) -> None:
        element = self._wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def _clear(self, locator: Locator) -> None:
        element = self._find(locator)
        modifier = Keys.COMMAND if sys.platform == "darwin" else Keys.CONTROL
        element.send_keys(modifier, "a")
        element.send_keys(Keys.BACKSPACE)

    def _type(self, locator: Locator, value: object) -> None:
        self._clear(locator)
        text = str(value)
        if text:
            self._find(locator).send_keys(text)

    def _select_by_value(self, locator: Locator, value: str) -> None:
        select = Select(self._find(locator))
        select.select_by_value(value)

    def _get_select_values(self, locator: Locator) -> List[str]:
        select = Select(self._find(locator))
        return [option.get_attribute("value") for option in select.options]

    def _get_text(self, locator: Locator) -> str:
        return self._find(locator).text.strip()

    def get_title(self) -> str:
        return self._driver.title
