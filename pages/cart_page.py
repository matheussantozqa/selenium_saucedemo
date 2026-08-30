import conftest
from selenium.webdriver.common.by import By

from pages.base_page import BasePage

class CartPage(BasePage):
    def __init__(self):
        self.driver = conftest.driver

        self.inventory_item_cart = (By.XPATH, "//div[@data-test='inventory-item'][.//div[@data-test='inventory-item-name' and text()='{}']]//button")
        self.continue_shopping_button = (By.XPATH, "//*[@id='continue-shopping']")

    def verify_item_in_cart(self, item_name):
        item = (self.inventory_item_cart[0], self.inventory_item_cart[1].format(item_name))
        self.verify_element_exists(item)

    def click_continue_shopping(self):
        self.click(self.continue_shopping_button)