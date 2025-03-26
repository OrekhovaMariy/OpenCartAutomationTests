import allure

from diplomnaya_open_cart_project.pages.login_page import LoginPage
from diplomnaya_open_cart_project.pages.main_page import MainPage
from diplomnaya_open_cart_project.pages.product_page import ProductPage
from diplomnaya_open_cart_project.pages.wish_list_page import WishListPage
from diplomnaya_open_cart_project.pages.locators import (LoginPageLocator, MainPageLocator, ProductPageLocator,
                                                         WishListPageLocator)
from diplomnaya_open_cart_project.test_data.tests_data import LOGIN_URL, MAIN_URL, BASE_URL
from diplomnaya_open_cart_project.test_data.tests_data import AdministrationPageData
from diplomnaya_open_cart_project.tests.precondition_postcondition_1 import registration_new_customer
from diplomnaya_open_cart_project.tests.precondition_postcondition_2 import add_new_product


@allure.feature('UI тесты')
@allure.story('Проверка избранных товаров')
@allure.title('Проверка избранных товаров')
def test_add_product_to_wish_list(browser, registration_new_customer, add_new_product):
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
    product_page.add_product_to_wish(product_cart=ProductPageLocator.PRODUCT_CART,
                                     product_name=AdministrationPageData.PRODUCT_NAME,
                                     wish_btn=ProductPageLocator.WISH_BUTTON,
                                     add_to_wish_list_alert=ProductPageLocator.ALERT_PRODUCT_SUCCESS_ADDED,
                                     wish_list_btn=MainPageLocator.WISH_LIST_BUTTON,
                                     my_wish_list=WishListPageLocator.MY_WISH_LIST)
    wish_list = WishListPage(browser)
    wish_list.check_product_in_wish_list(product_name=AdministrationPageData.PRODUCT_NAME,
                                         product_in_wish_list=WishListPageLocator.PRODUCT_IN_WISH_LIST)
    login_page.logout(my_account=LoginPageLocator.MY_ACCOUNT_BUTTON,
                     logout_btn=LoginPageLocator.LOGOUT_BUTTON,
                     logout_page=LoginPageLocator.LOGOUT_PAGE)
    main_page.click(MainPageLocator.WISH_LIST_WITH_1_PRODUCT_BUTTON)
    if main_page.browser.current_url != BASE_URL + LOGIN_URL:
        allure.attach(
            body=main_page.browser.get_screenshot_as_png(),
            name="screenshot_image",
            attachment_type=allure.attachment_type.PNG
        )
        raise ValueError
    else:
        login_page.logining_in_account(mail_input=LoginPageLocator.LOGIN_USER_EMAIL_INPUT,
                                       password_input=LoginPageLocator.LOGIN_USER_PASSWORD_INPUT,
                                       email=registration_new_customer["email"],
                                       password=registration_new_customer["password"],
                                       login_btn=LoginPageLocator.LOGIN_BUTTON,
                                       my_account=WishListPageLocator.MY_WISH_LIST)
        wish_list.check_product_in_wish_list(product_name=AdministrationPageData.PRODUCT_NAME,
                                             product_in_wish_list=WishListPageLocator.PRODUCT_IN_WISH_LIST)
        wish_list.delete_product_from_wish_list(delete_product_from_wish_list=WishListPageLocator.DELETE_PRODUCT_FROM_WISH_LIST,
                                                alert_success_delete=WishListPageLocator.ALERT_DELETE_PRODUCT_FROM_WISH_LIST,
                                                empty_wish_list=WishListPageLocator.EMPTY_WISH_LIST)
        wish_list.browser.refresh()
        assert wish_list.get_element(MainPageLocator.WISH_LIST_BUTTON).text == 'Wish List (0)'
