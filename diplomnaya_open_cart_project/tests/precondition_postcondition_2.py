import allure
import requests
import pytest
import time

from diplomnaya_open_cart_project.pages.locators import AdministrationPageLocator, ProductPageLocator
from diplomnaya_open_cart_project.tests.precondition_postcondition_1 import login_as_admin
from diplomnaya_open_cart_project.test_data.tests_data import AdministrationPageData


@allure.title('Добавление нового товара в разделе администратора')
@pytest.fixture
def add_new_product(request, browser):
    admin_page = login_as_admin(browser)
    admin_page.browser.logger.info("Adding new product")
    admin_page.get_element(AdministrationPageLocator.ADMIN_DASHBOARD, timeout=5)
    admin_page.open_admin_product_page(AdministrationPageLocator.ADMIN_CATALOG, AdministrationPageLocator.ADMIN_PRODUCTS)
    admin_page.click(AdministrationPageLocator.ADMIN_BTN_ADD_PRODUCT)
    admin_page.get_element(AdministrationPageLocator.ADMIN_ADD_PRODUCT_CART)
    if len(admin_page.get_elements(AdministrationPageLocator.ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART)) == len(AdministrationPageLocator.ADMIN_TAB_LIST_OF_PRODUCT_CART) + 1:
        admin_page.click(AdministrationPageLocator.ADMIN_TAB_LIST_OF_PRODUCT_CART[0]) \
            .input_value(AdministrationPageLocator.ADMIN_PRODUCT_NAME_INPUT, AdministrationPageData.PRODUCT_NAME)
        admin_page.input_value(AdministrationPageLocator.ADMIN_PRODUCT_MEGA_TAG_INPUT, AdministrationPageData.PRODUCT_NAME)
        admin_page.click(AdministrationPageLocator.ADMIN_TAB_LIST_OF_PRODUCT_CART[1]) \
            .input_value(AdministrationPageLocator.ADMIN_PRODUCT_MODEL, AdministrationPageData.MODEL)
        admin_page.click(AdministrationPageLocator.ADMIN_TAB_LIST_OF_PRODUCT_CART[10]) \
            .input_value(AdministrationPageLocator.ADMIN_SEO_KEYWORD, AdministrationPageData.SEO)
        admin_page.click(AdministrationPageLocator.ADMIN_BTN_SAVE_PRODUCT)
        admin_page.get_element(ProductPageLocator.ALERT_PRODUCT_MODIFIED)
        admin_page.browser.logger.info("New product was added")

    def fin():
        admin_page_fin = login_as_admin(browser)
        admin_page_fin.get_element(AdministrationPageLocator.ADMIN_DASHBOARD)
        admin_page_fin.browser.logger.info("Deleting product that was added before")
        admin_page_fin.select_product_for_delete(menu_catalog_locator=AdministrationPageLocator.ADMIN_CATALOG,
                                             menu_product_locator=AdministrationPageLocator.ADMIN_PRODUCTS,
                                             product_name_locator=AdministrationPageLocator.ADMIN_PRODUCT_NAME_INPUT,
                                             filter_btn=AdministrationPageLocator.ADMIN_PRODUCT_BTN_FILTER,
                                             check_box_locator=AdministrationPageLocator.ADMIN_CHECK_BOX_OF_PRODUCT,
                                             product_name=AdministrationPageData.PRODUCT_NAME)
        admin_page_fin.click(AdministrationPageLocator.ADMIN_BTN_DELETE_PRODUCT)
        admin_page_fin.browser.switch_to.alert.accept()
        admin_page_fin.get_element(ProductPageLocator.ALERT_PRODUCT_MODIFIED)
        admin_page_fin.browser.logger.info("Product was deleted")

    request.addfinalizer(fin)
    return admin_page