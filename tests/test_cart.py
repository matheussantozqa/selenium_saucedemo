from selenium.webdriver.common.by import By
import conftest 
import pytest



@pytest.mark.usefixtures("setup_teardown")
@pytest.mark.cart
class TestCartCT01:
    def test_ct01_add_products_cart(self):
        driver = conftest.driver
        #Login credenciais válidas e verificar se o login foi bem-sucedido
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()
        assert driver.find_element(By.XPATH, "//span[@class='title']").is_displayed()

        #Add mochila no carrinho e verificar se o item foi adicionado
        driver.find_element(By.XPATH, "//*[@id='item_4_title_link']").click()
        driver.find_element(By.XPATH, "//*[@id='add-to-cart']").click()
        driver.find_element(By.XPATH, "//*[@id='shopping_cart_container']").click()
        assert driver.find_element(By.XPATH, "//*[@id='item_4_title_link']").is_displayed()

        #Clicando no botão de continuar comprando e verificando se voltou para a página de produtos
        driver.find_element(By.XPATH, "//*[@id='continue-shopping']").click()
        assert driver.find_element(By.XPATH, "//span[@data-test='title' and text()='Products']").is_displayed()

        #Adicionando o item Sauce Labs Bike Light no carrinho e verificando se o item foi adicionado
        driver.find_element(By.XPATH, "//*[@id='add-to-cart-sauce-labs-bike-light']").click()
        driver.find_element(By.XPATH, "//*[@id='shopping_cart_container']").click()
        assert driver.find_element(By.XPATH, "//*[@id='item_4_title_link']").is_displayed()
        assert driver.find_element(By.XPATH, "//div[@data-test='inventory-item-name' and text()='Sauce Labs Bike Light']").is_displayed()

        #Clicando no botão de checkout e verificando se a página de checkout foi carregada
        driver.find_element(By.ID, "checkout").click()
        driver.find_element(By.XPATH, "//span[@data-test='title' and text()='Checkout: Your Information']").is_displayed()

        #Preenchendo os campos de informações do usuário, clicando no botão de continuar e verificando se a página de checkout foi carregada
        driver.find_element(By.XPATH, "//*[@data-test='firstName']").send_keys("Gil")
        driver.find_element(By.XPATH, "//*[@data-test='lastName']").send_keys("Cebola")
        driver.find_element(By.XPATH, "//*[@data-test='postalCode']").send_keys("12345")
        driver.find_element(By.XPATH, "//*[@data-test='continue']").click()
        assert driver.find_element(By.XPATH, "//span[@data-test='title' and text()='Checkout: Overview']").is_displayed()

