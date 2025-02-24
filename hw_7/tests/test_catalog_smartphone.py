import allure

from hw_7.pages.locators import PRODUCT_CATEGORY, PRODUCT_LIST, CATALOG_LINK_TEXT, CATALOG_BTN_LIST, CATALOG_LIST_GROUP
from hw_7.pages.catalog_smartphone import CatalogSmartphonePage


@allure.title('Проверка наличия товаров в категории Смартфоны')
def test_visibility_of_catalog(browser):
    page = CatalogSmartphonePage(browser)
    page.open(CatalogSmartphonePage.CATALOG_SMARTPHONE_URL)
    page.get_element(PRODUCT_CATEGORY)
    assert page.is_present(PRODUCT_LIST)


@allure.title('Проверка наличия списка товаров в меню')
def test_visibility_of_submenu(browser):
    page = CatalogSmartphonePage(browser)
    page.open(CatalogSmartphonePage.CATALOG_SMARTPHONE_URL)
    assert page.is_present(PRODUCT_LIST)


@allure.title('Проверка наличия ссылки на каталог Смартфонов')
def test_check_of_submenu_link(browser):
    page = CatalogSmartphonePage(browser)
    page.open(CatalogSmartphonePage.CATALOG_SMARTPHONE_URL)
    assert page.compare_result(plan=browser.url + CatalogSmartphonePage.CATALOG_SMARTPHONE_LINK_TEXT,
                        result=page.get_element(CATALOG_LINK_TEXT).get_attribute("href"))


@allure.title('Проверка наличия кнопок форматирования списка товаров')
def test_list_button(browser):
    page = CatalogSmartphonePage(browser)
    page.open(CatalogSmartphonePage.CATALOG_SMARTPHONE_URL)
    btn = page.get_element(CATALOG_BTN_LIST)
    btn.click()
    assert page.compare_result(plan="btn btn-light active", result=btn.get_attribute("class"))


@allure.title('Проверка наличия всех товаров в списке Смартфонов')
def test_list_group(browser):
    page = CatalogSmartphonePage(browser)
    page.open(CatalogSmartphonePage.CATALOG_SMARTPHONE_URL)
    list_of_elem = page.get_elements(CATALOG_LIST_GROUP)
    if len(page.CATALOG_SMARTPHONE_LIST_LINK_TEXT) == len(list_of_elem):
        for element in list_of_elem:
            assert element.get_attribute("href") in page.CATALOG_SMARTPHONE_LIST_LINK_TEXT
