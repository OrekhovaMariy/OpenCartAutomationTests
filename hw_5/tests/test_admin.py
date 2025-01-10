from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from pages.base_test_class import BaseTest
from tests.conftest import browser
from pages.urls_of_pages import ADMIN_URL, ADMIN_LINK_TEXT, ADMIN_IMG_CRS


def test_visibility_of_username(browser):
    BaseTest(ADMIN_URL).wait_for_element(browser, EC.visibility_of_element_located((By.CSS_SELECTOR, "#input-username")),
                                         3)


def test_visibility_of_password(browser):
    BaseTest(ADMIN_URL).wait_for_element(browser, EC.visibility_of_element_located((By.NAME, "password")), 3)


def test_button_clickable(browser):
    BaseTest(ADMIN_URL).wait_for_element(browser, EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")),
                                         3)


def test_link_of_opencart(browser):
    BaseTest(ADMIN_URL).wait_for_element(browser, EC.text_to_be_present_in_element_attribute((By.XPATH,
                                          "//*[text()='OpenCart']"),"href", ADMIN_LINK_TEXT), 3)


def test_validate_image_in_header(browser):
    image = BaseTest(ADMIN_URL).wait_for_element(browser, EC.visibility_of_element_located((By.TAG_NAME, "img")),
                                                 3)
    assert  ADMIN_IMG_CRS == image.get_attribute("src")
    assert  "OpenCart" == image.get_attribute("alt")
