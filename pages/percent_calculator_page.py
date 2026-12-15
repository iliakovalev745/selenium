from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class PercentCalculatorPage:
    URL = "https://www.calculator.net/percent-calculator.html"
    WAIT_SECONDS = 15

    MAIN_FIELDS = (
        (By.ID, "cpar1"),
        (By.ID, "cpar2"),
        (By.ID, "cpar3"),
    )
    RESULT = (By.CSS_SELECTOR, "p.verybigtext")
    CALCULATE_BUTTONS = (By.XPATH, "//input[@value='Calculate' or @value='calculate']")
    CLEAR_BUTTONS = (By.XPATH, "//input[@value='Clear' or @value='Reset' or @value='clear']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.WAIT_SECONDS)

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        self._dismiss_overlays()
        return self

    def _dismiss_overlays(self):
        candidates = [
            (By.ID, "cookie-consent"),
            (By.CSS_SELECTOR, "button[aria-label*='Accept']"),
            (By.XPATH, "//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'accept')]"),
            (By.XPATH, "//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'agree')]"),
        ]
        for locator in candidates:
            try:
                element = WebDriverWait(self.driver, 2).until(
                    EC.element_to_be_clickable(locator)
                )
                element.click()
            except Exception:
                pass

    def _visible_inputs(self):
        return [
            element for element in self.driver.find_elements(By.CSS_SELECTOR, "input[type='text'], input[type='number']")
            if element.is_displayed() and element.is_enabled()
        ]

    def _find_mode_inputs(self, mode):
        if mode == "of":
            ids = ["cpar4", "cpar5", "cpar6"]
            expected_count = 3
        elif mode == "is_percent":
            ids = ["cpar7", "cpar8", "cpar9"]
            expected_count = 3
        elif mode == "is_of":
            ids = ["cpar10", "cpar11", "cpar12"]
            expected_count = 3
        else:
            raise ValueError(f"Unknown calculation mode: {mode}")

        found = []
        for element_id in ids:
            matches = self.driver.find_elements(By.ID, element_id)
            if matches and matches[0].is_displayed():
                found.append(matches[0])
        if len(found) == expected_count:
            return found

        headings = {
            "of": "what is",
            "is_percent": "is what %",
            "is_of": "is",
        }
        heading = headings[mode]
        sections = self.driver.find_elements(By.XPATH, "//h2 | //h3 | //h4")
        for title in sections:
            if heading in title.text.strip().lower():
                container = title.find_element(By.XPATH, "./following::*[self::table or self::div][1]")
                candidates = container.find_elements(By.CSS_SELECTOR, "input[type='text'], input[type='number']")
                candidates = [item for item in candidates if item.is_displayed() and item.is_enabled()]
                if len(candidates) >= expected_count:
                    return candidates[:expected_count]

        visible = self._visible_inputs()
        start = {"of": 3, "is_percent": 6, "is_of": 9}[mode]
        selected = visible[start:start + expected_count]
        if len(selected) == expected_count:
            return selected
        raise TimeoutException(f"Could not locate input fields for mode '{mode}'")

    def _enter_values(self, mode, values):
        fields = self._find_mode_inputs(mode)
        if len(fields) != len(values):
            raise ValueError("The number of values does not match the selected mode")
        for field, value in zip(fields, values):
            field.clear()
            field.send_keys(str(value))
        return self

    def enter_percent_of(self, percent, amount):
        fields = self._find_mode_inputs("of")
        for field, value in zip(fields[:2], (percent, amount)):
            field.clear()
            field.send_keys(str(value))
        return self

    def enter_is_what_percent(self, part, whole):
        fields = self._find_mode_inputs("is_percent")
        for field, value in zip(fields, (part, whole)):
            field.clear()
            field.send_keys(str(value))
        return self

    def enter_is_percent_of_what(self, part, percent):
        fields = self._find_mode_inputs("is_of")
        for field, value in zip(fields, (part, percent)):
            field.clear()
            field.send_keys(str(value))
        return self

    def calculate(self, mode):
        fields = self._find_mode_inputs(mode)
        form = fields[0].find_element(By.XPATH, "./ancestor::form[1]")
        buttons = form.find_elements(By.XPATH, ".//input[@type='submit' or @type='button']")
        if not buttons:
            buttons = self.driver.find_elements(*self.CALCULATE_BUTTONS)
        for button in buttons:
            if button.is_displayed() and button.is_enabled():
                button.click()
                return self
        raise TimeoutException("Calculate button was not found")

    def calculate_percent_of(self):
        return self.calculate("of")

    def calculate_is_what_percent(self):
        return self.calculate("is_percent")

    def calculate_is_percent_of_what(self):
        return self.calculate("is_of")

    def get_result_text(self):
        candidates = self.driver.find_elements(*self.RESULT)
        visible = [item.text.strip() for item in candidates if item.is_displayed() and item.text.strip()]
        if visible:
            return visible[0]
        return ""

    def get_all_results_text(self):
        return " ".join(
            item.text.strip()
            for item in self.driver.find_elements(By.CSS_SELECTOR, "p.verybigtext, .verybigtext")
            if item.is_displayed() and item.text.strip()
        )

    def get_field_values(self, mode):
        return [field.get_attribute("value") for field in self._find_mode_inputs(mode)]

    def clear(self, mode="of"):
        fields = self._find_mode_inputs(mode)
        form = fields[0].find_element(By.XPATH, "./ancestor::form[1]")
        buttons = form.find_elements(By.XPATH, ".//input[@value='Clear' or @value='Reset']")
        if buttons:
            buttons[0].click()
        else:
            for field in fields:
                field.clear()
        return self

    def wait_for_result(self):
        return self.wait.until(
            lambda driver: self.get_all_results_text() or False
        )
