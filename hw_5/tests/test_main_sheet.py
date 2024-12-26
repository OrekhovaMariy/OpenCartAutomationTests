from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from hw_5.pages.main_sheet_data import MainSheet
from hw_5.tests.conftest import browser


def test_visibility_of_menu(browser):
    WebDriverWait(browser, 3).until(EC.visibility_of_element_located(MainSheet.MENU))


def test_element_tablets_in_menu(browser):
    WebDriverWait(browser, 3).until(EC.text_to_be_present_in_element_attribute(MainSheet.TABLETS_IN_MENU,
                                                                               "href", MainSheet.TABLETS_LINK_TEXT))


def test_carousel_banner(browser):
    el1 = WebDriverWait(browser, 7).until(EC.element_to_be_clickable(MainSheet.CAROUSEL_BANNER_0))
    el2 = WebDriverWait(browser, 7).until(EC.element_to_be_clickable(MainSheet.CAROUSEL_BANNER_1))
    assert MainSheet.CAROUSEL_ALT_0 == el1.get_attribute("alt")
    assert MainSheet.CAROUSEL_ALT_1 == el2.get_attribute("alt")


def test_featured(browser):
    WebDriverWait(browser, 3).until(EC.visibility_of_element_located(MainSheet.FEATURED_TEXT))


def test_my_account(browser):
    WebDriverWait(browser, 3).until(EC.element_to_be_clickable(MainSheet.MY_ACCOUNT))
