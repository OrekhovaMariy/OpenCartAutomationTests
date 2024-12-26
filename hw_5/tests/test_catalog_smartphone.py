from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from hw_5.pages.catalog_smartphone_data import CatalogSmartphone
from hw_5.tests.conftest import browser


def test_visibility_of_catalog(browser):
    browser.get(browser.url + CatalogSmartphone.CATALOG_SMARTPHONE_URL)
    WebDriverWait(browser, 3).until(EC.visibility_of_element_located(CatalogSmartphone.PRODUCT_CATALOG))
    WebDriverWait(browser, 3).until(EC.visibility_of_element_located(CatalogSmartphone.PRODUCT_LIST))


def test_visibility_of_submenu(browser):
    browser.get(browser.url + CatalogSmartphone.CATALOG_SMARTPHONE_URL)
    WebDriverWait(browser, 3).until(EC.visibility_of_element_located(CatalogSmartphone.SUB_MENU_LINK))


def test_check_of_submenu_link(browser):
    browser.get(browser.url + CatalogSmartphone.CATALOG_SMARTPHONE_URL)
    WebDriverWait(browser, 3).until(EC.text_to_be_present_in_element_attribute(CatalogSmartphone.SUB_MENU_LINK,
                                                                               "href", CatalogSmartphone.LINK_TEXT))


def test_list_button(browser):
    browser.get(browser.url + CatalogSmartphone.CATALOG_SMARTPHONE_URL)
    btn = WebDriverWait(browser, 3).until(EC.element_to_be_clickable(CatalogSmartphone.LIST_BUTTON))
    btn.click()
    assert CatalogSmartphone.ACTIVE_LIST_BUTTON == btn.get_attribute("class")


def test_list_group(browser):
    browser.get(browser.url + CatalogSmartphone.CATALOG_SMARTPHONE_URL)

    list_of_elem = WebDriverWait(browser, 3).until(EC.presence_of_all_elements_located(CatalogSmartphone.LIST_GROUP))
    assert len(CatalogSmartphone.LIST_LINK_TEXT) == len(list_of_elem)
    for element in list_of_elem:
        assert element.get_attribute("href") in CatalogSmartphone.LIST_LINK_TEXT
