import allure

from diplomnaya_open_cart_project.pages.login_page import LoginPage
from diplomnaya_open_cart_project.pages.main_page import MainPage
from diplomnaya_open_cart_project.pages.product_page import ProductPage
from diplomnaya_open_cart_project.pages.shopping_cart_page import ShoppingCartPage
from diplomnaya_open_cart_project.pages.locators import (LoginPageLocator, MainPageLocator, ProductPageLocator,
                                                         ShoppingCartLocator)
from diplomnaya_open_cart_project.test_data.tests_data import LOGIN_URL, MAIN_URL
from diplomnaya_open_cart_project.test_data.tests_data import AdministrationPageData
from diplomnaya_open_cart_project.tests.precondition_postcondition_1 import registration_new_customer
from diplomnaya_open_cart_project.tests.precondition_postcondition_2 import add_new_product


@allure.feature('UI тесты')
@allure.story('Проверка работы корзины')
@allure.title('Проверка товаров в корзине')
def test_add_product_to_shopping_cart(browser, registration_new_customer, add_new_product):
    login_page = LoginPage(browser)
    login_page.open(LOGIN_URL)
    login_page.logining_in_account(mail_input=LoginPageLocator.LOGIN_USER_EMAIL_INPUT,
                                   password_input=LoginPageLocator.LOGIN_USER_PASSWORD_INPUT,
                                   email=registration_new_customer["email"],
                                   password=registration_new_customer["password"],
                                   login_btn=LoginPageLocator.LOGIN_BUTTON, my_account=LoginPageLocator.LOGIN_MY_ACCOUNT)
    main_page = MainPage(browser)
    main_page.open(MAIN_URL)
    main_page.search_product(search_input=MainPageLocator.MAIN_SEARCH_INPUT,
                             product_name=AdministrationPageData.PRODUCT_NAME,
                             search_btn=MainPageLocator.MAIN_SEARCH_BUTTON,
                             search_result=MainPageLocator.SEARCH_PRODUCT_RESULT)
    product_page = ProductPage(browser)
    product_page.add_product_to_shopping_cart(product_cart=ProductPageLocator.PRODUCT_CART,
                                              product_name=AdministrationPageData.PRODUCT_NAME,
                                              add_to_shopping_cart_btn=ProductPageLocator.ADD_TO_CART,
                                              add_to_shopping_cart_alert=ProductPageLocator.ALERT_PRODUCT_SUCCESS_ADDED)
    product_page.check_header_cart(header_cart_btn=ProductPageLocator.HEADER_CART_BUTTON,
                                   product_name=AdministrationPageData.PRODUCT_NAME,
                                   product_name_in_header_cart=ShoppingCartLocator.PRODUCT_IN_HEADER_SHOPPING_CART,
                                   product_value_in_header_cart=ShoppingCartLocator.PRODUCT_VALUE_IN_HEADER_SHOPPING_CART,
                                   product_value=1)
    product_page.open_shopping_cart(shopping_cart_btn=ProductPageLocator.SHOPPING_CART_BUTTON,
                                    shopping_cart_link=ShoppingCartLocator.SHOPPING_CART_LINK)
    shopping_cart_page = ShoppingCartPage(browser)
    shopping_cart_page.change_product_quantity_in_shopping_cart(quantity_input=ShoppingCartLocator.QUANTITY_INPUT,
                                                                quantity=2,
                                                                alert_modified=ShoppingCartLocator.ALERT_PRODUCT_SUCCESS_MODIFIED,
                                                                update_btn=ShoppingCartLocator.UPDATE_BUTTON)
    product_page.check_header_cart(header_cart_btn=ProductPageLocator.HEADER_CART_BUTTON,
                                   product_name=AdministrationPageData.PRODUCT_NAME,
                                   product_name_in_header_cart=ShoppingCartLocator.PRODUCT_IN_HEADER_SHOPPING_CART,
                                   product_value_in_header_cart=ShoppingCartLocator.PRODUCT_VALUE_IN_HEADER_SHOPPING_CART,
                                   product_value=2)
    login_page.logout(my_account=LoginPageLocator.MY_ACCOUNT_BUTTON,
                     logout_btn=LoginPageLocator.LOGOUT_BUTTON,
                     logout_page=LoginPageLocator.LOGOUT_PAGE)
    shopping_cart_page.click(ProductPageLocator.SHOPPING_CART_BUTTON)
    shopping_cart_page.get_element(ShoppingCartLocator.EMPTY_SHOPPING_CART)
    login_page.open(LOGIN_URL)
    login_page.logining_in_account(mail_input=LoginPageLocator.LOGIN_USER_EMAIL_INPUT,
                                   password_input=LoginPageLocator.LOGIN_USER_PASSWORD_INPUT,
                                   email=registration_new_customer["email"],
                                   password=registration_new_customer["password"],
                                   login_btn=LoginPageLocator.LOGIN_BUTTON,
                                   my_account=LoginPageLocator.LOGIN_MY_ACCOUNT)
    product_page.open_shopping_cart(shopping_cart_btn=ProductPageLocator.SHOPPING_CART_BUTTON,
                                    shopping_cart_link=ShoppingCartLocator.SHOPPING_CART_LINK)
    shopping_cart_page.remove_product_from_shopping_cart(remove_btn=ShoppingCartLocator.REMOVE_PRODUCT_FROM_CART,
                                                         empty_cart=ShoppingCartLocator.EMPTY_SHOPPING_CART)
    assert shopping_cart_page.click(ProductPageLocator.HEADER_CART_BUTTON) \
               .get_element(ShoppingCartLocator.EMPTY_HEADER_SHOPPING_CART).text == 'Your shopping cart is empty!'
