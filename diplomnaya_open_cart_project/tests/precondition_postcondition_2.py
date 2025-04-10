import allure
import requests
import pytest

from diplomnaya_open_cart_project.pages.locators import AdministrationPageLocator, ProductPageLocator
from diplomnaya_open_cart_project.tests.precondition_postcondition_1 import login_as_admin
from diplomnaya_open_cart_project.test_data.product_data_generator import ProductData


@allure.title('Добавление нового товара в разделе администратора')
@pytest.fixture
def add_new_product(request, browser):
    product_data = ProductData()
    admin_page = login_as_admin(browser)
    admin_page.browser.logger.info(f"Adding new product through ui on admin_page with: "
                                   f" - name: {product_data.product_name}"
                                   f" - model: {product_data.model}"
                                   f" - seo: {product_data.seo}"
                                   )
    with allure.step(f"Adding new product through ui on admin_page with: "
                                   f" - name: {product_data.product_name}"
                                   f" - model: {product_data.model}"
                                   f" - seo: {product_data.seo}"
                     ):
        admin_page.get_element(AdministrationPageLocator.ADMIN_DASHBOARD, timeout=5)
        admin_page.open_admin_product_page(AdministrationPageLocator.ADMIN_CATALOG, AdministrationPageLocator.ADMIN_PRODUCTS)
        admin_page.click(AdministrationPageLocator.ADMIN_BTN_ADD_PRODUCT)
        admin_page.get_element(AdministrationPageLocator.ADMIN_ADD_PRODUCT_CART)
        if len(admin_page.get_elements(AdministrationPageLocator.ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART)) == len(AdministrationPageLocator.ADMIN_TAB_LIST_OF_PRODUCT_CART) + 1:
            admin_page.click(AdministrationPageLocator.ADMIN_TAB_LIST_OF_PRODUCT_CART[0]) \
                .input_value(AdministrationPageLocator.ADMIN_PRODUCT_NAME_INPUT, product_data.product_name)
            admin_page.input_value(AdministrationPageLocator.ADMIN_PRODUCT_MEGA_TAG_INPUT, product_data.product_name)
            admin_page.click(AdministrationPageLocator.ADMIN_TAB_LIST_OF_PRODUCT_CART[1]) \
                .input_value(AdministrationPageLocator.ADMIN_PRODUCT_MODEL, product_data.model)
            admin_page.click(AdministrationPageLocator.ADMIN_TAB_LIST_OF_PRODUCT_CART[10]) \
                .input_value(AdministrationPageLocator.ADMIN_SEO_KEYWORD, product_data.seo)
            admin_page.click(AdministrationPageLocator.ADMIN_BTN_SAVE_PRODUCT)
            admin_page.get_element(ProductPageLocator.ALERT_PRODUCT_MODIFIED)
            admin_page.browser.logger.debug("New product was added")

    def fin():
        admin_page_fin = login_as_admin(browser)
        admin_page_fin.get_element(AdministrationPageLocator.ADMIN_DASHBOARD)
        admin_page_fin.browser.logger.info(f"Deleting product through ui on admin_page"
                                           f" - name: {product_data.product_name}"
                                           f" - model: {product_data.model}"
                                           f" - seo: {product_data.seo}"
                                           )
        with allure.step(f"Deleting product through ui on admin_page"
                                           f" - name: {product_data.product_name}"
                                           f" - model: {product_data.model}"
                                           f" - seo: {product_data.seo}"
                         ):
            admin_page_fin.select_product_for_delete(menu_catalog_locator=AdministrationPageLocator.ADMIN_CATALOG,
                                                 menu_product_locator=AdministrationPageLocator.ADMIN_PRODUCTS,
                                                 product_name_locator=AdministrationPageLocator.ADMIN_PRODUCT_NAME_INPUT,
                                                 filter_btn=AdministrationPageLocator.ADMIN_PRODUCT_BTN_FILTER,
                                                 check_box_locator=AdministrationPageLocator.ADMIN_CHECK_BOX_OF_PRODUCT,
                                                 product_name=product_data.product_name)
            admin_page_fin.click(AdministrationPageLocator.ADMIN_BTN_DELETE_PRODUCT)
            admin_page_fin.browser.switch_to.alert.accept()
            admin_page_fin.get_element(ProductPageLocator.ALERT_PRODUCT_MODIFIED)
            admin_page_fin.browser.logger.debug("Product delete")

    request.addfinalizer(fin)
    return {"admin_page": admin_page, "product_data": product_data}
