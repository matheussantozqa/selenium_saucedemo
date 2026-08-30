import pytest
from pages.login_page import LoginPage
from pages.home_page import HomePage

# ===== Teste 1: Valid Login =====
@pytest.mark.usefixtures("setup_teardown")
@pytest.mark.login
class TestValidLoginCT01:
    def test_login_ct01(self):
        # Instance of the LoginPage class
        login_page = LoginPage()
        home_page = HomePage()
        # Login with valid credentials
        login_page.login("standard_user", "secret_sauce")
        # Verify that the home page is displayed after successful login
        home_page.is_title_displayed()

# ===== Teste 2: Invalid Login =====
@pytest.mark.usefixtures("setup_teardown")
@pytest.mark.login
class TestInvalidLoginCT02:
    def test_Invalid_login_ct02(self):
        # Instance of the LoginPage class
        login_page = LoginPage()
        # Login With Invalid Credentials
        login_page.login("standard_user", "abubalu")
        # Verify that the error message is displayed
        login_page.login_error_message()
