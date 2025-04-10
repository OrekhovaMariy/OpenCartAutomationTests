import allure
import pytest
import requests

from diplomnaya_open_cart_project.pages.administration_page import AdministrationPage
from diplomnaya_open_cart_project.db_connection.db_class import DBConnection
from diplomnaya_open_cart_project.pages.registration_page import RegistrationPage
from diplomnaya_open_cart_project.pages.locators import AdministrationPageLocator, RegistrationPageLocator
from diplomnaya_open_cart_project.test_data.tests_data import AdministrationPageData, RegistrationPageData


@allure.step("авторизация на странице админа")
def login_as_admin(browser):
    admin_page = AdministrationPage(browser)
    admin_page.logger.info(
        "Logining in admin_page with username = %s, password = %s" % (AdministrationPageData.LOGIN,
                                                                      AdministrationPageData.PASSWORD))
    with allure.step("Logining in admin_page with username = %s, password = %s" % (AdministrationPageData.LOGIN,
                                                                      AdministrationPageData.PASSWORD)):
        admin_page.open(AdministrationPageData.ADMIN_URL)
        admin_page.input_value_by_symbol(AdministrationPageLocator.USER_NAME, AdministrationPageData.LOGIN)
        admin_page.input_value_by_symbol(AdministrationPageLocator.USER_PASSWORD, AdministrationPageData.PASSWORD)
        admin_page.click(AdministrationPageLocator.ADMIN_SUBMIT_BTN)
        admin_page.get_element(AdministrationPageLocator.ADMIN_DASHBOARD, timeout=5)
        admin_page.browser.logger.debug("Logining in admin_page success")
        with allure.step("Logining in admin_page success"):
            return admin_page


@allure.step("создание нового пользователя")
@pytest.fixture
def registration_new_customer(request, browser):
    reg_page = RegistrationPage(browser)
    reg_page.open(RegistrationPageData.REGISTRATION_URL)
    reg_data = RegistrationPageData()
    reg_data.create_customers_data()
    reg_page.logger.info(f"Registration new customer through ui:"
                         f" - first_name: {reg_data.first_name}"
                         f" - last_name: {reg_data.last_name}"
                         f" - email: {reg_data.email}"
                         )
    with allure.step(f"Registration new customer through ui:"
                         f" - first_name: {reg_data.first_name}"
                         f" - last_name: {reg_data.last_name}"
                         f" - email: {reg_data.email}"
                     ):
        reg_page.filling_form(first_name_input=RegistrationPageLocator.REGISTRATION_FIRST_NAME_INPUT,
                              last_name_input=RegistrationPageLocator.REGISTRATION_LAST_NAME_INPUT,
                              mail_input=RegistrationPageLocator.REGISTRATION_MAIL_INPUT,
                              password_input=RegistrationPageLocator.REGISTRATION_PASSWORD_INPUT,
                              first_name=reg_data.first_name,
                              last_name=reg_data.last_name,
                              email=reg_data.email, password=reg_data.PASSWORD)
        reg_page.click(RegistrationPageLocator.REGISTRATION_AGREE_CHECKBOX)
        reg_page.click(RegistrationPageLocator.REGISTRATION_SUBMIT_BTN)
        reg_page.get_element(RegistrationPageLocator.REGISTRATION_SUCCESS_ADDING)
        reg_page.logger.debug(f"Customer with email={reg_data.email} was created")

    def fin():
        db_connection = DBConnection()
        db_connection.delete_customer_by_email(reg_data.email)
        db_connection.db_disconnect()

    request.addfinalizer(fin)
    return {"reg_page": reg_page,
            "email": reg_data.email,
            "password": reg_data.PASSWORD,
            "first_name": reg_data.first_name,
            "last_name": reg_data.last_name}
