from selenium.webdriver.common.by import By

class ProductsPage ():
    def __init__ (self, driver):
        self.driver = driver

    def add_to_cart_button (self):
        self.driver.find_element (By.ID, "add-to-cart-sauce-labs-bike-light").click()
    
    def go_to_cart(self):
        self.driver.find_element (By.CLASS_NAME, "shopping_cart_link").click()
    
