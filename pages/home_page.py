from pages.base_page import BasePage
import conftest
from selenium.webdriver.common.by import By


class HomePage(BasePage):
    def __init__(self):
        self.driver = conftest.driver
        self.title_locator = (By.XPATH, "//span[@class='title']")

        self.inventory_item = (By.XPATH, "//div[@data-test='inventory-item'][.//div[@data-test='inventory-item-name' and text()='{}']]//button")
        self.cart = (By.XPATH, "//div[@class='shopping_cart_container']")
        self.add_item_to_cart_button = (By.XPATH, "//*[text()='Add to cart']")

        self.cart_icon = (By.XPATH, "//*[@class='shopping_cart_link']")

    def is_title_displayed(self):
        self.verify_element_exists(self.title_locator)

    def add_item_to_cart(self, item_name):
        item = (self.inventory_item[0], self.inventory_item[1].format(item_name))
        self.click(item)
        self.click(self.add_item_to_cart_button)

    def click_cart_icon(self):
        self.click(self.cart_icon)