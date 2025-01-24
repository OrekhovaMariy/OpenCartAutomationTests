from hw_6.pages.locators import (REGISTRATION_TITLE, REGISTRATION_FIRST_NAME, REGISTRATION_SUBMIT_BTN,
                                 REGISTRATION_FIRST_NAME_INPUT, REGISTRATION_LINK_OF_LOGIN_PAGE)
from hw_6.pages.registration_page import RegistrationPage


def test_check_title_of_registration_sheet(browser):
    RegistrationPage(browser).check_text_to_be_present_in_element(REGISTRATION_TITLE,"Register Account")


def test_visibility_of_label_firstname_input(browser):
    RegistrationPage(browser).get_element(REGISTRATION_FIRST_NAME)


def test_button_clickable(browser):
    RegistrationPage(browser).check_element_to_be_clickable(REGISTRATION_SUBMIT_BTN)


def test_visibility_of_firstname_input(browser):
    RegistrationPage(browser).check_text_to_be_present_in_element_attribute(REGISTRATION_FIRST_NAME_INPUT,
                                       "placeholder", "First Name")


def test_link_of_login_page(browser):
    RegistrationPage(browser).check_text_to_be_present_in_element_attribute(REGISTRATION_LINK_OF_LOGIN_PAGE,
                                       "href", RegistrationPage.REGISTRATION_LINK_TEXT)
