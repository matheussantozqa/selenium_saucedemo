from selenium.webdriver.common.by import By
import conftest
import pytest
from pages.login_page import LoginPage

# ===== Teste 1: Login com credenciais válidas =====
@pytest.mark.usefixtures("setup_teardown")
@pytest.mark.login
class TestValidLoginCT01:
    def test_login_ct01(self):
        driver = conftest.driver
        login_page = LoginPage()
        login_page.login("standard_user", "secret_sauce")
        assert driver.find_element(By.XPATH, "//span[@class='title']").is_displayed()

# ===== Teste 2: Login com credenciais inválidas =====
@pytest.mark.usefixtures("setup_teardown")
@pytest.mark.login
class TestInvalidLoginCT02:
    def test_Invalid_login_ct02(self):
        driver = conftest.driver
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("abalast")
        driver.find_element(By.ID, "login-button").click()
        assert driver.find_element(By.XPATH, "//*[@data-test='error' and contains(text(), 'do not match')]").is_displayed()