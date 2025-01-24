from hw_6.pages.locators import BTN_CART_PRODUCT, TITLE_OF_PRODUCT, PRODUCT_SUBMENU_LINK, PRODUCT_DESCRIPTION, PRODUCT_WISH_BTN
from hw_6.pages.product_page import ProductPage


def test_clickable_btn_cart(browser):
    ProductPage(browser).check_element_to_be_clickable(BTN_CART_PRODUCT)


def test_check_title_of_product(browser):
    ProductPage(browser).check_text_to_be_present_in_element(TITLE_OF_PRODUCT, "HTC Touch HD")


def test_check_of_submenu_link(browser):
    ProductPage(browser).check_text_to_be_present_in_element_attribute(
             PRODUCT_SUBMENU_LINK,"href", ProductPage.PRODUCT_SMARTPHONE_LINK_TEXT)


def test_description(browser):
    ProductPage(browser).check_text_to_be_present_in_element(PRODUCT_DESCRIPTION,"Description")


def test_add_wish_btn(browser):
    ProductPage(browser).get_element(PRODUCT_WISH_BTN)
