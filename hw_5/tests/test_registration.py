from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from hw_5.pages.registration_data import RegistrationSheet
from hw_5.tests.conftest import browser


def test_check_title_of_registration_sheet(browser):
    browser.get(browser.url + RegistrationSheet.REGISTRATION_URL)
    WebDriverWait(browser, 3).until(EC.text_to_be_present_in_element(RegistrationSheet.TITLE_OF_REGISTRATION_SHEET,
                                                                               RegistrationSheet.TITLE_OF_REGISTRATION_SHEET_TEXT))


def test_visibility_of_label_firstname_input(browser):
    browser.get(browser.url + RegistrationSheet.REGISTRATION_URL)
    WebDriverWait(browser, 3).until(EC.visibility_of_element_located(RegistrationSheet.LABEL_FIRSTNAME_INPUT))


def test_button_clickable(browser):
    browser.get(browser.url + RegistrationSheet.REGISTRATION_URL)
    WebDriverWait(browser, 3).until(EC.element_to_be_clickable(RegistrationSheet.SUBMIT_BUTTON))


def test_visibility_of_firstname_input(browser):
    browser.get(browser.url + RegistrationSheet.REGISTRATION_URL)
    WebDriverWait(browser, 3).until(EC.text_to_be_present_in_element_attribute(RegistrationSheet.FIRSTNAME_INPUT,
                                                                               "placeholder",
                                                                               RegistrationSheet.FIRSTNAME_INPUT_TEXT))


def test_link_of_login_page(browser):
    browser.get(browser.url + RegistrationSheet.REGISTRATION_URL)
    WebDriverWait(browser, 3).until(EC.text_to_be_present_in_element_attribute(RegistrationSheet.LOGIN_PAGE_LINK,
                                                                               "href", RegistrationSheet.LINK_TEXT))

