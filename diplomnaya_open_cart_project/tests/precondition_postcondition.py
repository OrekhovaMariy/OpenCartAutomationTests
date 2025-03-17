import allure
import pytest
import logging
import requests
from selenium.common.exceptions import TimeoutException

from diplomnaya_open_cart_project.pages.administration_page import AdministrationPage
from diplomnaya_open_cart_project.pages.alert_element import AlertElements
from diplomnaya_open_cart_project.pages.registration_page import RegistrationPage
from diplomnaya_open_cart_project.pages.locators import AdministrationPageLocator, RegistrationPageLocator
from diplomnaya_open_cart_project.tests_data.tests_data import AdministrationPageData, RegistrationPageData


@allure.step("авторизация на странице админа")
@pytest.fixture
def logining_in_admin_page(browser):
    admin_page = AdministrationPage(browser)
    admin_page.logger.info(
        "Logining in admin_page with username = %s, password = %s" % (AdministrationPageData.LOGIN,
                                                                      AdministrationPageData.PASSWORD))
    admin_page.open(AdministrationPageData.ADMIN_URL)
    admin_page.input_value(AdministrationPageLocator.USER_NAME, AdministrationPageData.LOGIN)
    admin_page.input_value(AdministrationPageLocator.USER_PASSWORD, AdministrationPageData.PASSWORD)
    admin_page.click(AdministrationPageLocator.ADMIN_SUBMIT_BTN)
    return admin_page


def create_new_user(browser):
    reg_page = RegistrationPage(browser)
    reg_page.logger.info("Registration new customer")
    reg_page.open(RegistrationPageData.REGISTRATION_URL)
    reg_data = RegistrationPageData()
    reg_data.create_customers_data()
    reg_page.filling_form(first_name_input=RegistrationPageLocator.REGISTRATION_FIRST_NAME_INPUT,
                          last_name_input=RegistrationPageLocator.REGISTRATION_LAST_NAME_INPUT,
                          mail_input=RegistrationPageLocator.REGISTRATION_MAIL_INPUT,
                          password_input=RegistrationPageLocator.REGISTRATION_PASSWORD_INPUT,
                          first_name=reg_data.first_name,
                          last_name=reg_data.last_name,
                          email=reg_data.email, password=reg_data.PASSWORD) \
        .click(RegistrationPageLocator.REGISTRATION_AGREE_CHECKBOX) \
        .click(RegistrationPageLocator.REGISTRATION_SUBMIT_BTN)
    return reg_page


@allure.step("создание нового пользователя")
@pytest.fixture
def new_user(browser):
    reg_page = create_new_user(browser)
    try:
        reg_page.get_element(RegistrationPageLocator.REGISTRATION_SUCCESS_ADDING)
    except TimeoutException:
        new_user(browser)
    finally:

