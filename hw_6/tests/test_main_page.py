from hw_6.pages.locators import MAIN_MENU, MAIN_TABLETS_IN_MENU, MAIN_CAROUSEL_BANNER, MAIN_FEATURED, MAIN_MY_ACCOUNT
from hw_6.pages.main_page import MainPage


def test_visibility_of_menu(browser):
    MainPage(browser).get_element(MAIN_MENU)


def test_element_tablets_in_menu(browser):
    MainPage(browser).check_text_to_be_present_in_element_attribute(MAIN_TABLETS_IN_MENU,
                                  "href", MainPage.MAIN_TABLETS_LINK_TEXT)


def test_carousel_banner(browser):
    el = MainPage(browser).check_element_to_be_clickable(MAIN_CAROUSEL_BANNER, 10)
    assert "iPhone 6" == el.get_attribute("alt")


def test_featured(browser):
    MainPage(browser).get_element(MAIN_FEATURED)


def test_my_account(browser):
    MainPage(browser).check_element_to_be_clickable(MAIN_MY_ACCOUNT)
