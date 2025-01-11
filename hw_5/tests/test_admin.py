from selenium.webdriver.support import expected_conditions as EC

from hw_5.pages.locators import USER_NAME, USER_PASSWORD, ADMIN_SUBMIT_BTN, LINK_OPENCART, IMG_IN_HEADER
from hw_5.pages.base_test_class import BaseTest
from hw_5.tests.conftest import browser
from hw_5.pages.urls_of_pages import ADMIN_URL, ADMIN_LINK_TEXT, ADMIN_IMG_CRS


def test_visibility_of_username(browser):
    BaseTest(ADMIN_URL).wait_for_element(browser, EC.visibility_of_element_located(USER_NAME),3)


def test_visibility_of_password(browser):
    BaseTest(ADMIN_URL).wait_for_element(browser, EC.visibility_of_element_located(USER_PASSWORD), 3)


def test_button_clickable(browser):
    BaseTest(ADMIN_URL).wait_for_element(browser, EC.element_to_be_clickable(ADMIN_SUBMIT_BTN),3)


def test_link_of_opencart(browser):
    BaseTest(ADMIN_URL).wait_for_element(browser, EC.text_to_be_present_in_element_attribute(LINK_OPENCART,
                                         "href", ADMIN_LINK_TEXT), 3)


def test_validate_image_in_header(browser):
    image = BaseTest(ADMIN_URL).wait_for_element(browser, EC.visibility_of_element_located(IMG_IN_HEADER),3)
    assert  ADMIN_IMG_CRS == image.get_attribute("src")
    assert  "OpenCart" == image.get_attribute("alt")
