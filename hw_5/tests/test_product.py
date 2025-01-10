from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from pages.base_test_class import BaseTest
from tests.conftest import browser
from pages.urls_of_pages import PRODUCT_SMARTPHONE_URL, PRODUCT_SMARTPHONE_LINK_TEXT


def test_clickable_btn_cart(browser):
    BaseTest(PRODUCT_SMARTPHONE_URL).wait_for_element(browser, EC.element_to_be_clickable((By.XPATH,
                                                      "//*[@id='button-cart']")), 3)


def test_check_title_of_product(browser):
    BaseTest(PRODUCT_SMARTPHONE_URL).wait_for_element(browser, EC.text_to_be_present_in_element(
        (By.XPATH, "//*[@id='content']/div[1]/div[2]/h1"), "HTC Touch HD"), 3)


def test_check_of_submenu_link(browser):
    BaseTest(PRODUCT_SMARTPHONE_URL).wait_for_element(browser, EC.text_to_be_present_in_element_attribute(
        (By.LINK_TEXT, "HTC Touch HD"),"href", PRODUCT_SMARTPHONE_LINK_TEXT), 3)


def test_description(browser):
    BaseTest(PRODUCT_SMARTPHONE_URL).wait_for_element(browser, EC.text_to_be_present_in_element(
        (By.XPATH, "//*[@class='nav-link active']"), "Description"), 3)


def test_add_wish_btn(browser):
    BaseTest(PRODUCT_SMARTPHONE_URL).wait_for_element(browser, EC.element_to_be_clickable((By.LINK_TEXT,
                                                                                           "HTC Touch HD")), 3)
