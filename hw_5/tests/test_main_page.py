from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from pages.base_test_class import BaseTest
from tests.conftest import browser
from pages.urls_of_pages import MAIN_TABLETS_LINK_TEXT


def test_visibility_of_menu(browser):
    BaseTest("").wait_for_element(browser, EC.visibility_of_element_located((By.CSS_SELECTOR, "#menu")),3)


def test_element_tablets_in_menu(browser):
    BaseTest("").wait_for_element(browser, EC.text_to_be_present_in_element_attribute((By.XPATH,
                                        "//*[text()='Tablets']"), "href", MAIN_TABLETS_LINK_TEXT), 3)


def test_carousel_banner(browser):
    el = BaseTest("").wait_for_element(browser, EC.element_to_be_clickable((By.XPATH,
                                              "//*[@id='carousel-banner-0']/div[2]/div[1]/div/div/a/img")), 10)
    assert "iPhone 6" == el.get_attribute("alt")


def test_featured(browser):
    BaseTest("").wait_for_element(browser, EC.visibility_of_element_located((By.XPATH, "//*[text()='Featured']")),
                                        3)


def test_my_account(browser):
    BaseTest("").wait_for_element(browser, EC.element_to_be_clickable((By.LINK_TEXT, "My Account")))
