import conftest


class BasePage:
    def __init__(self):
        self.driver = conftest.driver

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def write(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def click(self, locator):
        element = self.find_element(locator)
        element.click()

    def verify_element_exists(self, locator):
        assert self.find_element(locator).is_displayed(), f"Element not found: '{locator}'"

    def get_element_text(self, locator):
        return self.find_element(locator).text

    def error_element_text(self, locator, expected_text):
        actual_text = self.get_element_text(locator)
        assert actual_text == expected_text, f"Expected Text: '{expected_text}' | Founded Text: {actual_text}"
        return actual_text

