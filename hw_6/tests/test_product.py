from selenium.webdriver.support import expected_conditions as EC

from hw_6.pages.locators import BTN_CART_PRODUCT, TITLE_OF_PRODUCT, PRODUCT_SUBMENU_LINK, PRODUCT_DESCRIPTION, PRODUCT_WISH_BTN
from hw_6.pages.base_page import BasePage
from hw_6.tests.conftest import browser
from hw_6.pages.urls_of_pages import PRODUCT_SMARTPHONE_URL, PRODUCT_SMARTPHONE_LINK_TEXT


def test_clickable_btn_cart(browser):
    BasePage(browser).wait_for_element(EC.element_to_be_clickable(BTN_CART_PRODUCT), PRODUCT_SMARTPHONE_URL)


def test_check_title_of_product(browser):
    BasePage(browser).wait_for_element(EC.text_to_be_present_in_element(TITLE_OF_PRODUCT,
                                                                        "HTC Touch HD"), PRODUCT_SMARTPHONE_URL)


def test_check_of_submenu_link(browser):
    BasePage(browser).wait_for_element(EC.text_to_be_present_in_element_attribute(
             PRODUCT_SUBMENU_LINK,"href", PRODUCT_SMARTPHONE_LINK_TEXT), PRODUCT_SMARTPHONE_URL)


def test_description(browser):
    BasePage(browser).wait_for_element(EC.text_to_be_present_in_element(PRODUCT_DESCRIPTION,
                                                                        "Description"), PRODUCT_SMARTPHONE_URL)


def test_add_wish_btn(browser):
    BasePage(browser).wait_for_element(EC.element_to_be_clickable(PRODUCT_WISH_BTN), PRODUCT_SMARTPHONE_URL)
