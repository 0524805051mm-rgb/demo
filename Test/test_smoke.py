from Pages.a_login_page import LoginPage
from Pages.b_products_page import ProductsPage
from Pages.c_cart_page import CartPage
import time



def test_smoke (driver):
    login_page_obj = LoginPage (driver)
    products_page_obj = ProductsPage (driver)
    cart_page_obj = CartPage (driver)
    login_page_obj.login ("standard_user", "secret_sauce")
    products_page_obj.add_product ()
    products_page_obj.go_to_cart ()
    cart_page_obj.checkout_btn ()
    cart_page_obj.checkout_information("user", "lastname", "234234")
    

