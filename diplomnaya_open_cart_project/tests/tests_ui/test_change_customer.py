import allure
import random

from diplomnaya_open_cart_project.pages.login_page import LoginPage
from diplomnaya_open_cart_project.pages.registration_page import RegistrationPage
from diplomnaya_open_cart_project.pages.customers_page import CustomersPage
from diplomnaya_open_cart_project.pages.administration_page import AdministrationPage
from diplomnaya_open_cart_project.pages.locators import (LoginPageLocator, CustomerPageLocator,
                                                         AdministrationPageLocator, RegistrationPageLocator)
from diplomnaya_open_cart_project.test_data.tests_data import LOGIN_URL
from diplomnaya_open_cart_project.test_data.tests_data import AdministrationPageData, RegistrationPageData
from diplomnaya_open_cart_project.tests.precondition_postcondition_1 import registration_new_customer, login_as_admin


@allure.feature('UI тесты')
@allure.story('Пользователи')
@allure.title('Изменение пользователя')
def test_change_customer(browser, registration_new_customer):
    browser.execute_script("window.open('');")
    browser.switch_to.window(browser.window_handles[1])
    admin_page = AdministrationPage(browser)
    admin_page.open(AdministrationPageData.ADMIN_URL)
    login_as_admin(browser)
    customer_page = CustomersPage(browser)
    customer_page.open_admin_customer_page(AdministrationPageLocator.ADMIN_CUSTOMER,
                                       AdministrationPageLocator.ADMIN_CUSTOMERS)
    customer_page.find_customer(filter_email_input=CustomerPageLocator.FILTER_EMAIL_INPUT,
                                email=registration_new_customer["email"],
                                filter_btn=CustomerPageLocator.FILTER_BUTTON,
                                email_fild=CustomerPageLocator.EMAIL_FILD)
    customer_page.click(CustomerPageLocator.EDIT_CUSTOMER_BUTTON)
    new_email = f"autotest{random.randrange(10000000,99999999)}@mail.ru"
    customer_page.change_email_customer(email_input=CustomerPageLocator.EDIT_FORM_EMAIL_INPUT,
                                        new_email=new_email,
                                        save_btn=CustomerPageLocator.SAVE_CUSTOMER_EDITION_BUTTON,
                                        success_alert=CustomerPageLocator.ALERT_CUSTOMER_MODIFIED)
    browser.switch_to.window(browser.window_handles[0])
    login_page = LoginPage(browser)
    login_page.logout(my_account=LoginPageLocator.MY_ACCOUNT_BUTTON,
                      logout_btn=LoginPageLocator.LOGOUT_BUTTON,
                      logout_page=LoginPageLocator.LOGOUT_PAGE)
    login_page.open(LOGIN_URL)
    login_page.logining_in_account(mail_input=LoginPageLocator.LOGIN_USER_EMAIL_INPUT,
                                   password_input=LoginPageLocator.LOGIN_USER_PASSWORD_INPUT,
                                   email=registration_new_customer["email"],
                                   password=registration_new_customer["password"],
                                   login_btn=LoginPageLocator.LOGIN_BUTTON,
                                   my_account=LoginPageLocator.ALERT_WARNING)
    login_page.logining_in_account(mail_input=LoginPageLocator.LOGIN_USER_EMAIL_INPUT,
                                   password_input=LoginPageLocator.LOGIN_USER_PASSWORD_INPUT,
                                   email=new_email, password=registration_new_customer["password"],
                                   login_btn=LoginPageLocator.LOGIN_BUTTON,
                                   my_account=LoginPageLocator.LOGIN_MY_ACCOUNT)
    browser.switch_to.window(browser.window_handles[1])
    browser.refresh()
    customer_page.change_password_customer(password_input=CustomerPageLocator.EDIT_FORM_PASSWORD_INPUT,
                                           confirm_password_input=CustomerPageLocator.EDIT_FORM_CONFIRM_INPUT,
                                           new_password=registration_new_customer["password"] * 2,
                                           save_btn=CustomerPageLocator.SAVE_CUSTOMER_EDITION_BUTTON,
                                           success_alert=CustomerPageLocator.ALERT_CUSTOMER_MODIFIED)
    browser.switch_to.window(browser.window_handles[0])
    login_page.logout(my_account=LoginPageLocator.MY_ACCOUNT_BUTTON,
                      logout_btn=LoginPageLocator.LOGOUT_BUTTON,
                      logout_page=LoginPageLocator.LOGOUT_PAGE)
    login_page.open(LOGIN_URL)
    login_page.logining_in_account(mail_input=LoginPageLocator.LOGIN_USER_EMAIL_INPUT,
                                   password_input=LoginPageLocator.LOGIN_USER_PASSWORD_INPUT,
                                   email=new_email, password=registration_new_customer["password"],
                                   login_btn=LoginPageLocator.LOGIN_BUTTON,
                                   my_account=LoginPageLocator.ALERT_WARNING)
    login_page.logining_in_account(mail_input=LoginPageLocator.LOGIN_USER_EMAIL_INPUT,
                                   password_input=LoginPageLocator.LOGIN_USER_PASSWORD_INPUT,
                                   email=new_email, password=registration_new_customer["password"] * 2,
                                   login_btn=LoginPageLocator.LOGIN_BUTTON,
                                   my_account=LoginPageLocator.LOGIN_MY_ACCOUNT)

    login_page.logout(my_account=LoginPageLocator.MY_ACCOUNT_BUTTON,
                      logout_btn=LoginPageLocator.LOGOUT_BUTTON,
                      logout_page=LoginPageLocator.LOGOUT_PAGE)
    reg_page = RegistrationPage(browser)
    reg_page.open(RegistrationPageData.REGISTRATION_URL)
    reg_page.filling_form(first_name_input=RegistrationPageLocator.REGISTRATION_FIRST_NAME_INPUT,
                          last_name_input=RegistrationPageLocator.REGISTRATION_LAST_NAME_INPUT,
                          mail_input=RegistrationPageLocator.REGISTRATION_MAIL_INPUT,
                          password_input=RegistrationPageLocator.REGISTRATION_PASSWORD_INPUT,
                          first_name=registration_new_customer["first_name"],
                          last_name=registration_new_customer["last_name"],
                          email=new_email, password=registration_new_customer["password"] * 2)
    reg_page.click(RegistrationPageLocator.REGISTRATION_AGREE_CHECKBOX)
    reg_page.click(RegistrationPageLocator.REGISTRATION_SUBMIT_BTN)
    assert reg_page.get_element(RegistrationPageLocator.ALERT_WARNING)
    browser.switch_to.window(browser.window_handles[1])
    browser.refresh()
    customer_page.change_email_customer(email_input=CustomerPageLocator.EDIT_FORM_EMAIL_INPUT,
                                        new_email=registration_new_customer["email"],
                                        save_btn=CustomerPageLocator.SAVE_CUSTOMER_EDITION_BUTTON,
                                        success_alert=CustomerPageLocator.ALERT_CUSTOMER_MODIFIED)
