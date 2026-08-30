from selenium.webdriver.common.by import By
import pytest

from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.cart_page import CartPage


@pytest.mark.usefixtures("setup_teardown")
@pytest.mark.cart
class TestCartCT01:
    def test_ct01_add_products_cart(self):
        # Instances of the page objects
        login_page = LoginPage()
        home_page = HomePage()
        cart_page = CartPage()

        # Variables
        username = "standard_user"
        password = "secret_sauce"
        item1 = "Sauce Labs Backpack"
        item2 = "Sauce Labs Bike Light"

        # Login with valid credentials
        login_page.login(username, password)

        # Verify that the home page is displayed after successful login
        home_page.is_title_displayed()

        #Add mochila no carrinho e verificar se o item foi adicionado
        home_page.add_item_to_cart(item1)

        # #Verificando se o item foi adicionado ao carrinho
        home_page.click_cart_icon()
        cart_page.verify_item_in_cart(item1)

        # #Clicando no botão de continuar comprando e verificando se voltou para a página de produtos
        cart_page.click_continue_shopping()
        home_page.is_title_displayed()

        # #Adicionando o item Sauce Labs Bike Light no carrinho e verificando se o item foi adicionado
        home_page.add_item_to_cart(item2)
        home_page.click_cart_icon()
        cart_page.verify_item_in_cart(item2)
        cart_page.verify_item_in_cart(item1)

        # #Clicando no botão de checkout e verificando se a página de checkout foi carregada
        # driver.find_element(By.ID, "checkout").click()
        # driver.find_element(By.XPATH, "//span[@data-test='title' and text()='Checkout: Your Information']").is_displayed()

        # #Preenchendo os campos de informações do usuário, clicando no botão de continuar e verificando se a página de checkout foi carregada
        # driver.find_element(By.XPATH, "//*[@data-test='firstName']").send_keys("Gil")
        # driver.find_element(By.XPATH, "//*[@data-test='lastName']").send_keys("Cebola")
        # driver.find_element(By.XPATH, "//*[@data-test='postalCode']").send_keys("12345")
        # driver.find_element(By.XPATH, "//*[@data-test='continue']").click()
        # assert driver.find_element(By.XPATH, "//span[@data-test='title' and text()='Checkout: Overview']").is_displayed()

