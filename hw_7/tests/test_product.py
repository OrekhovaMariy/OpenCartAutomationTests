import allure

from hw_7.pages.locators import BTN_CART_PRODUCT, TITLE_OF_PRODUCT, PRODUCT_SUBMENU_LINK, PRODUCT_DESCRIPTION, PRODUCT_WISH_BTN
from hw_7.pages.product_page import ProductPage


@allure.title('Проверка кликабельности кнопки сортировки продуктов')
def test_clickable_btn_cart(browser):
    page = ProductPage(browser)
    page.open(ProductPage.PRODUCT_SMARTPHONE_URL)
    assert page.is_element_to_be_clickable(BTN_CART_PRODUCT)


@allure.title('Проверка наличия заголовка продукта')
def test_check_title_of_product(browser):
    page = ProductPage(browser)
    page.open(ProductPage.PRODUCT_SMARTPHONE_URL)
    assert page.is_text_to_be_present_in_element(TITLE_OF_PRODUCT, "HTC Touch HD")


@allure.title('Проверка наличия подменю')
def test_check_of_submenu_link(browser):
    page = ProductPage(browser)
    page.open(ProductPage.PRODUCT_SMARTPHONE_URL)
    assert page.compare_result(plan=ProductPage.PRODUCT_SMARTPHONE_LINK_TEXT,
                        result=page.get_element(PRODUCT_SUBMENU_LINK).get_attribute("href"))


@allure.title('Проверка наличия описания товара')
def test_description(browser):
    page = ProductPage(browser)
    page.open(ProductPage.PRODUCT_SMARTPHONE_URL)
    assert page.is_text_to_be_present_in_element(PRODUCT_DESCRIPTION,"Description")


@allure.title('Проверка наличия кнопки добавления в избранное')
def test_add_wish_btn(browser):
    page = ProductPage(browser)
    page.open(ProductPage.PRODUCT_SMARTPHONE_URL)
    assert page.is_present(PRODUCT_WISH_BTN)
