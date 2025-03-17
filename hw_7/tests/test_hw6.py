import allure

from hw_7.pages.alert_element import AlertElements
from selenium.common.exceptions import TimeoutException

from hw_7.pages.locators import (CURRENCY_MENU, CURRENCY_ICON, CURRENCY_ITEMS,
                                 SUCCESS_ALERT,
                                 REGISTRATION_FIRST_NAME_INPUT, REGISTRATION_LAST_NAME_INPUT,
                                 REGISTRATION_MAIL_INPUT, REGISTRATION_PASSWORD_INPUT, REGISTRATION_AGREE_CHECKBOX,
                                 REGISTRATION_SUBMIT_BTN, REGISTRATION_SUCCESS_ADDING, REGISTRATION_DANGEROUS_ALERT,
                                 USER_NAME, USER_PASSWORD, ADMIN_SUBMIT_BTN, ADMIN_DASHBOARD,
                                 ADMIN_CATALOG, ADMIN_PRODUCTS, ADMIN_BTN_ADD_PRODUCT, ADMIN_ADD_PRODUCT_CART,
                                 ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART, ADMIN_TAB_LIST_OF_PRODUCT_CART,
                                 ADMIN_PRODUCT_NAME_INPUT, ADMIN_PRODUCT_MEGA_TAG_INPUT, ADMIN_PRODUCT_MODEL,
                                 ADMIN_BTN_SAVE_PRODUCT, ADMIN_SEO_KEYWORD, ADMIN_FIND_PRODUCT_BY_NAME,
                                 ADMIN_BTN_FILTER, ADMIN_CHECK_BOX_OF_PRODUCT, ADMIN_BTN_DELETE_PRODUCT)
from hw_7.pages.registration_page import RegistrationPage
from hw_7.pages.currency_page import CurrencyPage
from hw_7.pages.admin_page import AdminPage


@allure.title('Добавление нового товара в разделе администратора')
def test_add_new_product(browser):
    admin_page = AdminPage(browser)
    admin_page.open(AdminPage.ADMIN_URL)
    admin_page.logining_in_admin(USER_NAME,
                           USER_PASSWORD, AdminPage.LOGIN, AdminPage.PASSWORD, ADMIN_SUBMIT_BTN)
    admin_page.get_element(ADMIN_DASHBOARD)
    admin_page.open_admin_product_page(ADMIN_CATALOG, ADMIN_PRODUCTS)
    # admin_page.search_customers_in_main_menu()
    # admin_page.open_customer_list()

    admin_page.click(ADMIN_BTN_ADD_PRODUCT)
    admin_page.get_element(ADMIN_ADD_PRODUCT_CART)
    if len(admin_page.get_elements(ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART)) == len(ADMIN_TAB_LIST_OF_PRODUCT_CART) + 1:
        admin_page.click(ADMIN_TAB_LIST_OF_PRODUCT_CART[0]) \
            .input_value(ADMIN_PRODUCT_NAME_INPUT, admin_page.PRODUCT_NAME)
        admin_page.input_value(ADMIN_PRODUCT_MEGA_TAG_INPUT, admin_page.PRODUCT_NAME)
        admin_page.click(ADMIN_TAB_LIST_OF_PRODUCT_CART[1]) \
            .input_value(ADMIN_PRODUCT_MODEL, admin_page.MODEL)
        admin_page.click(ADMIN_TAB_LIST_OF_PRODUCT_CART[10]) \
            .input_value(ADMIN_SEO_KEYWORD, admin_page.SEO)
        admin_page.click(ADMIN_BTN_SAVE_PRODUCT)
        assert AlertElements(browser, SUCCESS_ALERT).alert.text == AlertElements.ALERT_SUCCESS_MODIFIED_PRODUCTS
    else:
        raise AssertionError


@allure.title('Удаление товара из списка в разделе администартора')
def test_delete_product(browser):
    admin_page = AdminPage(browser)
    admin_page.open(AdminPage.ADMIN_URL)
    admin_page.logining_in_admin(USER_NAME, USER_PASSWORD, AdminPage.LOGIN, AdminPage.PASSWORD, ADMIN_SUBMIT_BTN)
    admin_page.get_element(ADMIN_DASHBOARD)
    admin_page.select_product_for_delete(ADMIN_CATALOG, ADMIN_PRODUCTS, ADMIN_FIND_PRODUCT_BY_NAME, ADMIN_BTN_FILTER,
                                       ADMIN_CHECK_BOX_OF_PRODUCT)
    admin_page.click(ADMIN_BTN_DELETE_PRODUCT)
    admin_page.browser.switch_to.alert.accept()
    assert AlertElements(browser, SUCCESS_ALERT).alert.text == AlertElements.ALERT_SUCCESS_MODIFIED_PRODUCTS


@allure.title('Регистрация нового пользователя в магазине opencart')
def test_registration_new_client(browser):
    reg_page = RegistrationPage(browser)
    reg_page.open(RegistrationPage.REGISTRATION_URL)
    reg_page.filling_form(REGISTRATION_FIRST_NAME_INPUT, REGISTRATION_LAST_NAME_INPUT,
        REGISTRATION_MAIL_INPUT, REGISTRATION_PASSWORD_INPUT,RegistrationPage.FIRSTNAME, RegistrationPage.LASTNAME,
        RegistrationPage.EMAIL, RegistrationPage.PASSWORD) \
        .click(REGISTRATION_AGREE_CHECKBOX) \
        .click(REGISTRATION_SUBMIT_BTN)
    try:
        reg_page.get_element(REGISTRATION_SUCCESS_ADDING)
        assert reg_page.is_present(REGISTRATION_SUCCESS_ADDING).text == RegistrationPage.REGISTRATION_SUCCESS_TEXT
    except TimeoutException:
        assert AlertElements(browser,
                             REGISTRATION_DANGEROUS_ALERT).alert.text == RegistrationPage.REGISTRATION_DANGEROUS_TEXT


@allure.title('Переключение валют из верхнего меню opencart')
def test_change_currency(browser):
    currency_page = CurrencyPage(browser)
    currency_page.open("")
    currency_page.click(CURRENCY_MENU).click_currency(CURRENCY_ITEMS, 1)
    assert currency_page.compare_result(plan=CurrencyPage(browser).get_element(CURRENCY_ICON).text,
                                        result=CurrencyPage(browser).click(
                                            CURRENCY_MENU).get_currency_name(CURRENCY_ITEMS, 1)[0])
