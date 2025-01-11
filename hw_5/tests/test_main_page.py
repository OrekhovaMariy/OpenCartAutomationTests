from selenium.webdriver.support import expected_conditions as EC

from hw_5.pages.locators import MAIN_MENU, MAIN_TABLETS_IN_MENU, MAIN_CAROUSEL_BANNER, MAIN_FEATURED, MAIN_MY_ACCOUNT
from hw_5.pages.base_test_class import BaseTest
from hw_5.tests.conftest import browser
from hw_5.pages.urls_of_pages import MAIN_TABLETS_LINK_TEXT


def test_visibility_of_menu(browser):
    BaseTest("").wait_for_element(browser, EC.visibility_of_element_located(MAIN_MENU),3)


def test_element_tablets_in_menu(browser):
    BaseTest("").wait_for_element(browser, EC.text_to_be_present_in_element_attribute(MAIN_TABLETS_IN_MENU,
                                  "href", MAIN_TABLETS_LINK_TEXT), 3)


def test_carousel_banner(browser):
    el = BaseTest("").wait_for_element(browser, EC.element_to_be_clickable(MAIN_CAROUSEL_BANNER), 10)
    assert "iPhone 6" == el.get_attribute("alt")


def test_featured(browser):
    BaseTest("").wait_for_element(browser, EC.visibility_of_element_located(MAIN_FEATURED),3)


def test_my_account(browser):
    BaseTest("").wait_for_element(browser, EC.element_to_be_clickable(MAIN_MY_ACCOUNT), 3)
