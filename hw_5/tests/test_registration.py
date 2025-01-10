from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from pages.base_test_class import BaseTest
from tests.conftest import browser
from pages.urls_of_pages import REGISTRATION_URL, REGISTRATION_LINK_TEXT


def test_check_title_of_registration_sheet(browser):
    BaseTest(REGISTRATION_URL).wait_for_element(browser, EC.text_to_be_present_in_element(
        (By.XPATH, "//*[@id='content']/h1"), "Register Account"), 3)


def test_visibility_of_label_firstname_input(browser):
    BaseTest(REGISTRATION_URL).wait_for_element(browser, EC.visibility_of_element_located((By.CSS_SELECTOR,
                                                 "label[for=input-firstname]")),3 )


def test_button_clickable(browser):
    BaseTest(REGISTRATION_URL).wait_for_element(browser, EC.element_to_be_clickable((By.CSS_SELECTOR,
                                                                                     "button[type='submit']")), 3)


def test_visibility_of_firstname_input(browser):
    BaseTest(REGISTRATION_URL).wait_for_element(browser, EC.text_to_be_present_in_element_attribute(
        (By.CSS_SELECTOR, "input[name=firstname]"),"placeholder", "First Name"), 3)


def test_link_of_login_page(browser):
    BaseTest(REGISTRATION_URL).wait_for_element(browser, EC.text_to_be_present_in_element_attribute(
        (By.XPATH, "//*[text()='login page']"),"href", REGISTRATION_LINK_TEXT))

