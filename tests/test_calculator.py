import os
import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.calculator_page import CalculatorPage


class TestSimpleCalculator(unittest.TestCase):
    def setUp(self):
        options = Options()
        if os.getenv("HEADLESS", "1") != "0":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,800")
        options.add_argument("--disable-gpu")
        self.driver = webdriver.Chrome(options=options)
        self.page = CalculatorPage(self.driver)
        try:
            self.page.open()
        except Exception:
            self.driver.quit()
            raise

    def tearDown(self):
        self.driver.quit()

    def test_initial_state_and_operations(self):
        self.assertEqual(self.page.get_available_operations(), ["+", "-", "*", "/"])
        self.assertEqual(self.page.get_result_text(), "0 + 0 = 0")

    def test_addition(self):
        result = self.page.calculate(15, 7, "+")
        self.assertEqual(result, "15 + 7 = 22")
        self.assertEqual(self.page.get_result_value(), "22")

    def test_subtraction_positive_and_negative_result(self):
        self.assertEqual(self.page.calculate(20, 8, "-"), "20 - 8 = 12")
        self.assertEqual(self.page.calculate(3, 10, "-"), "3 - 10 = -7")

    def test_multiplication(self):
        self.assertEqual(self.page.calculate(6, 7, "*"), "6 * 7 = 42")
        self.assertEqual(self.page.calculate(99, 0, "*"), "99 * 0 = 0")
        self.assertEqual(self.page.calculate(-4, 5, "*"), "-4 * 5 = -20")

    def test_division_integer_and_float(self):
        self.assertEqual(self.page.calculate(20, 4, "/"), "20 / 4 = 5")
        self.assertEqual(self.page.calculate(5.5, 2, "/"), "5.5 / 2 = 2.75")

    def test_exponentiation_not_supported_in_ui(self):
        self.assertNotIn("**", self.page.get_available_operations())
        with self.assertRaises(ValueError):
            self.page.select_operation("**")

    def test_division_by_zero_returns_null(self):
        self.assertEqual(self.page.calculate(10, 0, "/"), "10 / 0 = null")
        self.assertEqual(self.page.calculate(0, 0, "/"), "0 / 0 = null")
        self.assertEqual(self.page.calculate(-10, 0, "/"), "-10 / 0 = null")

    def test_increment_and_decrement_buttons(self):
        self.page.increment_first(2)
        self.page.decrement_second(1)
        self.assertEqual(self.page.get_result_text(), "2 + -1 = 1")

        self.page.decrement_first(1)
        self.page.increment_second(3)
        self.assertEqual(self.page.get_result_text(), "1 + 2 = 3")

    def test_boundary_zeros_and_negative_operands(self):
        self.assertEqual(self.page.calculate(0, 0, "-"), "0 - 0 = 0")
        self.assertEqual(self.page.calculate(-5, -8, "+"), "-5 + -8 = -13")
        self.assertEqual(self.page.calculate(-4, -3, "*"), "-4 * -3 = 12")

    def test_boundary_floats_and_large_numbers(self):
        self.page.calculate(0.1, 0.2, "+")
        self.assertAlmostEqual(float(self.page.get_result_value()), 0.3, places=10)

        self.assertEqual(
            self.page.calculate(1000000, 1000000, "*"),
            "1000000 * 1000000 = 1000000000000",
        )

    def test_clear_inputs_resets_result(self):
        self.page.calculate(12, 8, "+")
        self.assertEqual(self.page.get_result_value(), "20")

        self.page.clear_first_number()
        self.page.clear_second_number()
        self.assertEqual(self.page.get_result_text(), "0 + 0 = 0")

    def test_invalid_non_numeric_input(self):
        result = self.page.calculate("abc", 5, "+")
        self.assertEqual(result, "null + 5 = null")


if __name__ == "__main__":
    unittest.main()
