from hw_6.pages.locators import PRODUCT_CATEGORY, PRODUCT_LIST, CATALOG_LINK_TEXT, CATALOG_BTN_LIST, CATALOG_LIST_GROUP
from hw_6.pages.catalog_smartphone import CatalogSmartphonePage


def test_visibility_of_catalog(browser):
    CatalogSmartphonePage(browser).get_element(PRODUCT_CATEGORY)
    CatalogSmartphonePage(browser).get_element(PRODUCT_LIST)


def test_visibility_of_submenu(browser):
    CatalogSmartphonePage(browser).get_element(PRODUCT_LIST)


def test_check_of_submenu_link(browser):
    CatalogSmartphonePage(browser).check_text_to_be_present_in_element_attribute(
        CATALOG_LINK_TEXT,"href", CatalogSmartphonePage.CATALOG_SMARTPHONE_LINK_TEXT)


def test_list_button(browser):
    btn = CatalogSmartphonePage(browser).check_element_to_be_clickable(CATALOG_BTN_LIST)
    btn.click()
    assert "btn btn-light active" == btn.get_attribute("class")


def test_list_group(browser):
    list_of_elem = CatalogSmartphonePage(browser).get_elements(CATALOG_LIST_GROUP)
    assert len(CatalogSmartphonePage.CATALOG_SMARTPHONE_LIST_LINK_TEXT) == len(list_of_elem)
    for element in list_of_elem:
        assert element.get_attribute("href") in CatalogSmartphonePage.CATALOG_SMARTPHONE_LIST_LINK_TEXT
