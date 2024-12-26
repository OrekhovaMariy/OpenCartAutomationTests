from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from hw_5.pages.admin_data import LoginAdmin
from hw_5.tests.conftest import browser


def test_visibility_of_username(browser):
    browser.get(browser.url + LoginAdmin.ADMIN_URL)
    WebDriverWait(browser, 3).until(EC.visibility_of_element_located(LoginAdmin.USERNAME_INPUT))


def test_visibility_of_password(browser):
    browser.get(browser.url + LoginAdmin.ADMIN_URL)
    WebDriverWait(browser, 3).until(EC.visibility_of_element_located(LoginAdmin.PASSWORD_INPUT))


def test_button_clickable(browser):
    browser.get(browser.url + LoginAdmin.ADMIN_URL)
    WebDriverWait(browser, 3).until(EC.element_to_be_clickable(LoginAdmin.SUBMIT_BUTTON))


def test_link_of_opencart(browser):
    browser.get(browser.url + LoginAdmin.ADMIN_URL)
    WebDriverWait(browser, 3).until(EC.text_to_be_present_in_element_attribute(LoginAdmin.OPENCART_LINK,
                                                                               "href", LoginAdmin.LINK_TEXT))


def test_validate_image_in_header(browser):
    browser.get(browser.url + LoginAdmin.ADMIN_URL)

    image = WebDriverWait(browser, 3).until(EC.visibility_of_element_located(LoginAdmin.TITLE_TEXT))
    assert  LoginAdmin.IMG_CRS == image.get_attribute("src")
    assert  LoginAdmin.IMG_ALT == image.get_attribute("alt")
