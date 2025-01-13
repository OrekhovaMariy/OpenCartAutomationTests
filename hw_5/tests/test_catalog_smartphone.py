from selenium.webdriver.support import expected_conditions as EC

from hw_5.pages.locators import PRODUCT_CATEGORY, PRODUCT_LIST, CATALOG_LINK_TEXT, CATALOG_BTN_LIST, CATALOG_LIST_GROUP
from hw_5.pages.base_test_class import BaseTest
from hw_5.tests.conftest import browser
from hw_5.pages.urls_of_pages import (CATALOG_SMARTPHONE_URL, CATALOG_SMARTPHONE_LINK_TEXT,
                                 CATALOG_SMARTPHONE_LIST_LINK_TEXT)


def test_visibility_of_catalog(browser):
    BaseTest(CATALOG_SMARTPHONE_URL).wait_for_element(browser, EC.visibility_of_element_located(PRODUCT_CATEGORY),3)
    BaseTest(CATALOG_SMARTPHONE_URL).wait_for_element(browser, EC.visibility_of_element_located(PRODUCT_LIST), 3)


def test_visibility_of_submenu(browser):
    BaseTest(CATALOG_SMARTPHONE_URL).wait_for_element(browser, EC.visibility_of_element_located(PRODUCT_LIST), 3)


def test_check_of_submenu_link(browser):
    BaseTest(CATALOG_SMARTPHONE_URL).wait_for_element(browser, EC.text_to_be_present_in_element_attribute(
        CATALOG_LINK_TEXT,"href", CATALOG_SMARTPHONE_LINK_TEXT), 3)


def test_list_button(browser):
    btn = BaseTest(CATALOG_SMARTPHONE_URL).wait_for_element(browser, EC.element_to_be_clickable(CATALOG_BTN_LIST), 3)
    btn.click()
    assert "btn btn-light active" == btn.get_attribute("class")


def test_list_group(browser):
    list_of_elem = BaseTest(CATALOG_SMARTPHONE_URL).wait_for_element(browser,
                            EC.presence_of_all_elements_located(CATALOG_LIST_GROUP), 3)
    assert len(CATALOG_SMARTPHONE_LIST_LINK_TEXT) == len(list_of_elem)
    for element in list_of_elem:
        assert element.get_attribute("href") in CATALOG_SMARTPHONE_LIST_LINK_TEXT
