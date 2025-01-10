from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from pages.base_test_class import BaseTest
from tests.conftest import browser
from pages.urls_of_pages import (CATALOG_SMARTPHONE_URL, CATALOG_SMARTPHONE_LINK_TEXT,
                                 CATALOG_SMARTPHONE_LIST_LINK_TEXT)


def test_visibility_of_catalog(browser):
    BaseTest(CATALOG_SMARTPHONE_URL).wait_for_element(browser, EC.visibility_of_element_located((By.ID,
                                                      "product-category")),3)
    BaseTest(CATALOG_SMARTPHONE_URL).wait_for_element(browser, EC.visibility_of_element_located((By.ID,
                                                      "product-list")), 3)


def test_visibility_of_submenu(browser):
    BaseTest(CATALOG_SMARTPHONE_URL).wait_for_element(browser, EC.visibility_of_element_located((By.LINK_TEXT,
                                                      "Phones & PDAs")), 3)


def test_check_of_submenu_link(browser):
    BaseTest(CATALOG_SMARTPHONE_URL).wait_for_element(browser, EC.text_to_be_present_in_element_attribute(
        (By.LINK_TEXT, "Phones & PDAs"),"href", CATALOG_SMARTPHONE_LINK_TEXT), 3)


def test_list_button(browser):
    btn = BaseTest(CATALOG_SMARTPHONE_URL).wait_for_element(browser, EC.element_to_be_clickable((By.CSS_SELECTOR,
                                                            "#button-list")), 3)
    btn.click()
    assert "btn btn-light active" == btn.get_attribute("class")


def test_list_group(browser):
    list_of_elem = BaseTest(CATALOG_SMARTPHONE_URL).wait_for_element(browser, EC.presence_of_all_elements_located(
                                                                    (By.XPATH, "//*[@id='column-left']/div[1]/a")), 3)
    assert len(CATALOG_SMARTPHONE_LIST_LINK_TEXT) == len(list_of_elem)
    for element in list_of_elem:
        assert element.get_attribute("href") in CATALOG_SMARTPHONE_LIST_LINK_TEXT
