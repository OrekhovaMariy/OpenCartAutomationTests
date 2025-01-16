from selenium.webdriver.support import expected_conditions as EC

from hw_6.pages.locators import USER_NAME, USER_PASSWORD, ADMIN_SUBMIT_BTN, LINK_OPENCART, IMG_IN_HEADER
from hw_6.pages.base_page import BasePage
from hw_6.tests.conftest import browser
from hw_6.pages.urls_of_pages import ADMIN_URL, ADMIN_LINK_TEXT, ADMIN_IMG_CRS


def test_visibility_of_username(browser):
    BasePage(browser).wait_for_element(EC.visibility_of_element_located(USER_NAME),ADMIN_URL)


def test_visibility_of_password(browser):
    BasePage(browser).wait_for_element(EC.visibility_of_element_located(USER_PASSWORD), ADMIN_URL)


def test_button_clickable(browser):
    BasePage(browser).wait_for_element(EC.element_to_be_clickable(ADMIN_SUBMIT_BTN), ADMIN_URL)


def test_link_of_opencart(browser):
    BasePage(browser).wait_for_element(EC.text_to_be_present_in_element_attribute(LINK_OPENCART,
                                         "href", ADMIN_LINK_TEXT), ADMIN_URL)


def test_validate_image_in_header(browser):
    image = BasePage(browser).wait_for_element(EC.visibility_of_element_located(IMG_IN_HEADER), ADMIN_URL)
    assert  ADMIN_IMG_CRS == image.get_attribute("src")
    assert  "OpenCart" == image.get_attribute("alt")
