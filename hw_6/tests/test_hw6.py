from selenium.webdriver.support import expected_conditions as EC
from hw_6.pages.alert_element import AlertElements

from hw_6.pages.locators import (CURRENCY_MENU, CURRENCY_ICON, CURRENCY_ITEMS,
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
from hw_6.pages.registration_page import RegistrationPage
from hw_6.pages.currency_page import CurrencyPage
from hw_6.pages.admin_page import AdminPage


# Добавление нового товара в разделе администратора.
def test_add_new_product(browser):
    admin_page = AdminPage(browser, "Smartphone", "u-1125",
                           "smartphone_u_1125").logining_in_admin(USER_NAME,
                           USER_PASSWORD, "user","bitnami", ADMIN_SUBMIT_BTN)
    admin_page.get_element(ADMIN_DASHBOARD)
    admin_page.open_admin_product_page(ADMIN_CATALOG, ADMIN_PRODUCTS)
    admin_page.click(ADMIN_BTN_ADD_PRODUCT)
    admin_page.get_element(ADMIN_ADD_PRODUCT_CART)
    assert len(admin_page.get_elements(ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART)) == len(ADMIN_TAB_LIST_OF_PRODUCT_CART) + 1
    admin_page.click(ADMIN_TAB_LIST_OF_PRODUCT_CART[0]) \
        .input_value(ADMIN_PRODUCT_NAME_INPUT, admin_page.product_name)
    admin_page.input_value(ADMIN_PRODUCT_MEGA_TAG_INPUT, admin_page.product_name)
    admin_page.click(ADMIN_TAB_LIST_OF_PRODUCT_CART[1]) \
        .input_value(ADMIN_PRODUCT_MODEL, admin_page.model)
    admin_page.click(ADMIN_TAB_LIST_OF_PRODUCT_CART[10]) \
        .input_value(ADMIN_SEO_KEYWORD, admin_page.seo)
    admin_page.click(ADMIN_BTN_SAVE_PRODUCT)
    AlertElements(browser, SUCCESS_ALERT)


# Удаление товара из списка в разделе администартора.
def test_delete_product(browser):
    admin_page = AdminPage(browser, "Smartphone", "u-1125",
                           "Smartphone_u_1125").logining_in_admin(USER_NAME,
                           USER_PASSWORD, "user","bitnami", ADMIN_SUBMIT_BTN)
    admin_page.get_element(ADMIN_DASHBOARD)
    admin_page.select_product_for_delete(ADMIN_CATALOG, ADMIN_PRODUCTS, ADMIN_FIND_PRODUCT_BY_NAME, ADMIN_BTN_FILTER,
                                       ADMIN_CHECK_BOX_OF_PRODUCT)
    admin_page.click(ADMIN_BTN_DELETE_PRODUCT)
    admin_page.browser.switch_to.alert.accept()
    AlertElements(browser, SUCCESS_ALERT)


        # Регистрация нового пользователя в магазине opencart.
def test_registration_new_client(browser):
    reg_page = RegistrationPage(browser).filling_form(REGISTRATION_FIRST_NAME_INPUT, REGISTRATION_LAST_NAME_INPUT,
        REGISTRATION_MAIL_INPUT, REGISTRATION_PASSWORD_INPUT,"u", "u",
        "u@mail.ru", "test") \
        .click(REGISTRATION_AGREE_CHECKBOX) \
        .click(REGISTRATION_SUBMIT_BTN)
    if reg_page.get_element(REGISTRATION_SUCCESS_ADDING).text != "Your Account Has Been Created!":
        assert AlertElements(browser, REGISTRATION_DANGEROUS_ALERT)


# Переключение валют из верхнего меню opencart.
def test_change_currency(browser):
    CurrencyPage(browser).click(CURRENCY_MENU).click_currency(CURRENCY_ITEMS, 1)
    assert (CurrencyPage(browser).get_element(CURRENCY_ICON).text == CurrencyPage(browser).click(CURRENCY_MENU).get_currency_name(CURRENCY_ITEMS, 1)[0])
