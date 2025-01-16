from selenium.webdriver.support import expected_conditions as EC

from hw_6.pages.locators import MAIN_MENU, MAIN_TABLETS_IN_MENU, MAIN_CAROUSEL_BANNER, MAIN_FEATURED, MAIN_MY_ACCOUNT
from hw_6.pages.base_page import BasePage
from hw_6.tests.conftest import browser
from hw_6.pages.urls_of_pages import MAIN_TABLETS_LINK_TEXT


def test_visibility_of_menu(browser):
    BasePage(browser).wait_for_element(EC.visibility_of_element_located(MAIN_MENU),"")


def test_element_tablets_in_menu(browser):
    BasePage(browser).wait_for_element(EC.text_to_be_present_in_element_attribute(MAIN_TABLETS_IN_MENU,
                                  "href", MAIN_TABLETS_LINK_TEXT), "")


def test_carousel_banner(browser):
    el = BasePage(browser).wait_for_element(EC.element_to_be_clickable(MAIN_CAROUSEL_BANNER), "", 10)
    assert "iPhone 6" == el.get_attribute("alt")


def test_featured(browser):
    BasePage(browser).wait_for_element(EC.visibility_of_element_located(MAIN_FEATURED),"")


def test_my_account(browser):
    BasePage(browser).wait_for_element(EC.element_to_be_clickable(MAIN_MY_ACCOUNT), "")
