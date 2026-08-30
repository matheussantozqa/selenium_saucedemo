import conftest
from selenium.webdriver.common.by import By

from pages.home_page import HomePage
from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self):
        self.driver = conftest.driver
        self.username_field = (By.ID, "user-name")
        self.password_field = (By.ID, "password")
        self.login_button = (By.ID, "login-button")

        self.error_message_locator = (By.XPATH, "//*[@data-test='error']")
        self.error_message_text = "Epic sadface: Username and password do not match any user in this service"

    def login(self, USERNAME, PASSWORD):
        self.write(self.username_field, USERNAME)
        self.write(self.password_field, PASSWORD)
        self.click(self.login_button)


    def login_error_message(self):
        assert self.error_element_text(self.error_message_locator, self.error_message_text)