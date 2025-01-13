from selenium.webdriver.support import expected_conditions as EC

from hw_5.pages.locators import (REGISTRATION_TITLE, REGISTRATION_FIRST_NAME, REGISTRATION_SUBMIT_BTN,
                                 REGISTRATION_FIRST_NAME_INPUT, REGISTRATION_LINK_OF_LOGIN_PAGE)
from hw_5.pages.base_test_class import BaseTest
from hw_5.tests.conftest import browser
from hw_5.pages.urls_of_pages import REGISTRATION_URL, REGISTRATION_LINK_TEXT


def test_check_title_of_registration_sheet(browser):
    BaseTest(REGISTRATION_URL).wait_for_element(browser, EC.text_to_be_present_in_element(
             REGISTRATION_TITLE, "Register Account"), 3)


def test_visibility_of_label_firstname_input(browser):
    BaseTest(REGISTRATION_URL).wait_for_element(browser, EC.visibility_of_element_located(REGISTRATION_FIRST_NAME),3 )


def test_button_clickable(browser):
    BaseTest(REGISTRATION_URL).wait_for_element(browser, EC.element_to_be_clickable(REGISTRATION_SUBMIT_BTN), 3)


def test_visibility_of_firstname_input(browser):
    BaseTest(REGISTRATION_URL).wait_for_element(browser, EC.text_to_be_present_in_element_attribute(
             REGISTRATION_FIRST_NAME_INPUT,"placeholder", "First Name"), 3)


def test_link_of_login_page(browser):
    BaseTest(REGISTRATION_URL).wait_for_element(browser, EC.text_to_be_present_in_element_attribute(
             REGISTRATION_LINK_OF_LOGIN_PAGE,"href", REGISTRATION_LINK_TEXT))
