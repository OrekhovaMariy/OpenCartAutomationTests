from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from hw_5.pages.product_data import ProductSheet
from hw_5.tests.conftest import browser


def test_clickable_btn_cart(browser):
    browser.get(browser.url + ProductSheet.PRODUCT_SMARTPHONE_URL)
    WebDriverWait(browser, 3).until(EC.element_to_be_clickable(ProductSheet.BUTTON_CART))


def test_check_title_of_product(browser):
    browser.get(browser.url + ProductSheet.PRODUCT_SMARTPHONE_URL)
    WebDriverWait(browser, 3).until(EC.text_to_be_present_in_element(ProductSheet.TITLE_OF_PRODUCT,
                                                                               ProductSheet.TITLE_OF_PRODUCT_TEXT))


def test_check_of_submenu_link(browser):
    browser.get(browser.url + ProductSheet.PRODUCT_SMARTPHONE_URL)
    WebDriverWait(browser, 3).until(EC.text_to_be_present_in_element_attribute(ProductSheet.SUB_MENU_LINK,
                                                                               "href", ProductSheet.LINK_TEXT))


def test_description(browser):
    browser.get(browser.url + ProductSheet.PRODUCT_SMARTPHONE_URL)
    WebDriverWait(browser, 3).until(EC.text_to_be_present_in_element(ProductSheet.DESCRIPTION,
                                                                     ProductSheet.DESCRIPTION_TEXT))


def test_add_wish_btn(browser):
    browser.get(browser.url + ProductSheet.PRODUCT_SMARTPHONE_URL)
    WebDriverWait(browser, 3).until(EC.element_to_be_clickable(ProductSheet.SUB_MENU_LINK))
