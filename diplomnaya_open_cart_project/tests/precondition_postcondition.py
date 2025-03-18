import allure
import pytest
import logging
import requests
from selenium.common.exceptions import TimeoutException

from diplomnaya_open_cart_project.pages.administration_page import AdministrationPage
from diplomnaya_open_cart_project.pages.alert_element import AlertElements
from diplomnaya_open_cart_project.pages.customers_page import CustomersPage
from diplomnaya_open_cart_project.pages.registration_page import RegistrationPage
from diplomnaya_open_cart_project.pages.locators import (ALERT, AdministrationPageLocator, RegistrationPageLocator,
                                                         CustomerPageLocator)
from diplomnaya_open_cart_project.test_data.tests_data import (AdministrationPageData, RegistrationPageData,
                                                               ALERT_SUCCESS_MODIFIED_CUSTOMER)


def login_as_admin(browser):
    admin_page = AdministrationPage(browser)
    admin_page.open(AdministrationPageData.ADMIN_URL)
    admin_page.input_value(AdministrationPageLocator.USER_NAME, AdministrationPageData.LOGIN)
    admin_page.input_value(AdministrationPageLocator.USER_PASSWORD, AdministrationPageData.PASSWORD)
    admin_page.click(AdministrationPageLocator.ADMIN_SUBMIT_BTN)
    return admin_page


@allure.step("авторизация на странице админа")
@pytest.fixture
def logining_in_admin_page(browser):
    admin_page = login_as_admin(browser)
    admin_page.logger.info(
        "Logining in admin_page with username = %s, password = %s" % (AdministrationPageData.LOGIN,
                                                                      AdministrationPageData.PASSWORD))
    return admin_page


def create_new_customer(browser):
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
    print
    reg_page.get_element(RegistrationPageLocator.REGISTRATION_SUCCESS_ADDING)
    reg_page.logger.info(f"Customer with email={reg_data.email} was created")
    return {"reg_page": reg_page, "email": reg_data.email, "password": reg_data.PASSWORD}


@allure.step("создание нового пользователя")
@pytest.fixture
def registration_new_customer(request, browser):
    reg_page = create_new_customer(browser)

    def fin():
        login_as_admin(browser)
        customer_page = CustomersPage(browser)
        try:
            customer_page.select_customer(customer=CustomerPageLocator.CUSTOMER,
                                          customers=CustomerPageLocator.CUSTOMERS,
                                          email_input=CustomerPageLocator.EMAIL_INPUT,
                                          email=reg_page["email"], btn_filter=CustomerPageLocator.BUTTON_FILTER,
                                          email_body=CustomerPageLocator.EMAIL_BODY)
            customer_page.click(CustomerPageLocator.CHECK_BOX_CUSTOMER)
            customer_page.browser.switch_to.alert.accept()
            if AlertElements(browser, ALERT).alert.text == ALERT_SUCCESS_MODIFIED_CUSTOMER:
                customer_page.logger.info("Customer have been deleted")
            else:
                customer_page.logger.debug("Customer have been deleted")
        except ValueError:
            customer_page.logger.debug("Customer haven't been find in list of customers")

    request.addfinalizer(fin)
    return reg_page