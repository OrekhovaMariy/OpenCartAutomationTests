from selenium.webdriver.support import expected_conditions as EC

from hw_5.pages.locators import BTN_CART_PRODUCT, TITLE_OF_PRODUCT, PRODUCT_SUBMENU_LINK, PRODUCT_DESCRIPTION, PRODUCT_WISH_BTN
from hw_5.pages.base_test_class import BaseTest
from hw_5.tests.conftest import browser
from hw_5.pages.urls_of_pages import PRODUCT_SMARTPHONE_URL, PRODUCT_SMARTPHONE_LINK_TEXT


def test_clickable_btn_cart(browser):
    BaseTest(PRODUCT_SMARTPHONE_URL).wait_for_element(browser, EC.element_to_be_clickable(BTN_CART_PRODUCT), 3)


def test_check_title_of_product(browser):
    BaseTest(PRODUCT_SMARTPHONE_URL).wait_for_element(browser,
             EC.text_to_be_present_in_element(TITLE_OF_PRODUCT, "HTC Touch HD"), 3)


def test_check_of_submenu_link(browser):
    BaseTest(PRODUCT_SMARTPHONE_URL).wait_for_element(browser, EC.text_to_be_present_in_element_attribute(
             PRODUCT_SUBMENU_LINK,"href", PRODUCT_SMARTPHONE_LINK_TEXT), 3)


def test_description(browser):
    BaseTest(PRODUCT_SMARTPHONE_URL).wait_for_element(browser, EC.text_to_be_present_in_element(
             PRODUCT_DESCRIPTION, "Description"), 3)


def test_add_wish_btn(browser):
    BaseTest(PRODUCT_SMARTPHONE_URL).wait_for_element(browser, EC.element_to_be_clickable(PRODUCT_WISH_BTN), 3)
