from selenium.webdriver.support import expected_conditions as EC

from hw_6.pages.locators import (REGISTRATION_TITLE, REGISTRATION_FIRST_NAME, REGISTRATION_SUBMIT_BTN,
                                 REGISTRATION_FIRST_NAME_INPUT, REGISTRATION_LINK_OF_LOGIN_PAGE)
from hw_6.pages.base_page import BasePage
from hw_6.tests.conftest import browser
from hw_6.pages.urls_of_pages import REGISTRATION_URL, REGISTRATION_LINK_TEXT


def test_check_title_of_registration_sheet(browser):
    BasePage(browser).wait_for_element(EC.text_to_be_present_in_element(REGISTRATION_TITLE,
                                                                        "Register Account"), REGISTRATION_URL)


def test_visibility_of_label_firstname_input(browser):
    BasePage(browser).wait_for_element(EC.visibility_of_element_located(REGISTRATION_FIRST_NAME), REGISTRATION_URL )


def test_button_clickable(browser):
    BasePage(browser).wait_for_element(EC.element_to_be_clickable(REGISTRATION_SUBMIT_BTN), REGISTRATION_URL)


def test_visibility_of_firstname_input(browser):
    BasePage(browser).wait_for_element(EC.text_to_be_present_in_element_attribute(REGISTRATION_FIRST_NAME_INPUT,
                                       "placeholder", "First Name"), REGISTRATION_URL)


def test_link_of_login_page(browser):
    BasePage(browser).wait_for_element(EC.text_to_be_present_in_element_attribute(REGISTRATION_LINK_OF_LOGIN_PAGE,
                                       "href", REGISTRATION_LINK_TEXT), REGISTRATION_URL)
