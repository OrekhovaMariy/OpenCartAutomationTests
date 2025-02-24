import allure

from hw_7.pages.locators import MAIN_MENU, MAIN_TABLETS_IN_MENU, MAIN_CAROUSEL_BANNER, MAIN_FEATURED, MAIN_MY_ACCOUNT
from hw_7.pages.main_page import MainPage


@allure.title('Проверка видимости главного меню')
def test_visibility_of_menu(browser):
    page = MainPage(browser)
    page.open("")
    assert page.is_present(MAIN_MENU)


@allure.title('Проверка наличия в главном меню ссылки на планшеты')
def test_element_tablets_in_menu(browser):
    page = MainPage(browser)
    page.open("")
    assert page.compare_result(plan=MainPage.MAIN_TABLETS_LINK_TEXT,
                        result=page.get_element(MAIN_TABLETS_IN_MENU).get_attribute("href"))


@allure.title('Проверка наличия товара в баннере-карусели')
def test_carousel_banner(browser):
    page = MainPage(browser)
    page.open("")
    el = page.get_element(MAIN_CAROUSEL_BANNER, 10)
    assert page.compare_result(plan="iPhone 6", result=el.get_attribute("alt"))


@allure.title('Проверка наличия описания товаров')
def test_featured(browser):
    page = MainPage(browser)
    page.open("")
    assert page.is_present(MAIN_FEATURED)


@allure.title('Проверка кликабельности ссылки на Мой аккаунт')
def test_my_account(browser):
    page = MainPage(browser)
    page.open("")
    assert page.is_element_to_be_clickable(MAIN_MY_ACCOUNT)
