from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False
})

driver = webdriver.Chrome(options=options)
driver.implicitly_wait(5)
driver.maximize_window()
driver.get("https://www.saucedemo.com/")

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
assert driver.find_element(By.XPATH, "//span[@class='title']").is_displayed()

driver.find_element(By.XPATH, "//*[@id='item_4_title_link']").click()
driver.find_element(By.XPATH, "//*[@id='add-to-cart']").click()
driver.find_element(By.XPATH, "//*[@id='shopping_cart_container']").click()
assert driver.find_element(By.XPATH, "//*[@id='item_4_title_link']").is_displayed()
