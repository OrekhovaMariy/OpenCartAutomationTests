from selenium.webdriver.support import expected_conditions as EC

from hw_6.pages.locators import PRODUCT_CATEGORY, PRODUCT_LIST, CATALOG_LINK_TEXT, CATALOG_BTN_LIST, CATALOG_LIST_GROUP
from hw_6.pages.base_page import BasePage
from hw_6.tests.conftest import browser
from hw_6.pages.urls_of_pages import (CATALOG_SMARTPHONE_URL, CATALOG_SMARTPHONE_LINK_TEXT,
                                 CATALOG_SMARTPHONE_LIST_LINK_TEXT)


def test_visibility_of_catalog(browser):
    BasePage(browser).wait_for_element(EC.visibility_of_element_located(PRODUCT_CATEGORY), CATALOG_SMARTPHONE_URL)
    BasePage(browser).wait_for_element(EC.visibility_of_element_located(PRODUCT_LIST), CATALOG_SMARTPHONE_URL)


def test_visibility_of_submenu(browser):
    BasePage(browser).wait_for_element(EC.visibility_of_element_located(PRODUCT_LIST), CATALOG_SMARTPHONE_URL)


def test_check_of_submenu_link(browser):
    BasePage(browser).wait_for_element(EC.text_to_be_present_in_element_attribute(
        CATALOG_LINK_TEXT,"href", CATALOG_SMARTPHONE_LINK_TEXT), CATALOG_SMARTPHONE_URL)


def test_list_button(browser):
    btn = BasePage(browser).wait_for_element(EC.element_to_be_clickable(CATALOG_BTN_LIST), CATALOG_SMARTPHONE_URL)
    btn.click()
    assert "btn btn-light active" == btn.get_attribute("class")


def test_list_group(browser):
    list_of_elem = BasePage(browser).wait_for_element(EC.presence_of_all_elements_located(CATALOG_LIST_GROUP),
                                                      CATALOG_SMARTPHONE_URL)
    assert len(CATALOG_SMARTPHONE_LIST_LINK_TEXT) == len(list_of_elem)
    for element in list_of_elem:
        assert element.get_attribute("href") in CATALOG_SMARTPHONE_LIST_LINK_TEXT
