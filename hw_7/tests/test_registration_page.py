import allure

from hw_7.pages.locators import (REGISTRATION_TITLE, REGISTRATION_FIRST_NAME, REGISTRATION_SUBMIT_BTN,
                                 REGISTRATION_FIRST_NAME_INPUT, REGISTRATION_LINK_OF_LOGIN_PAGE)
from hw_7.pages.registration_page import RegistrationPage


@allure.title('Валидация заголовка страницы регистрации')
def test_check_title_of_registration_sheet(browser):
    page = RegistrationPage(browser)
    page.open(RegistrationPage.REGISTRATION_URL)
    assert page.is_text_to_be_present_in_element(REGISTRATION_TITLE,"Register Account")


@allure.title('Проверка наличия поля для ввода имени')
def test_visibility_of_label_firstname_input(browser):
    page = RegistrationPage(browser)
    page.open(RegistrationPage.REGISTRATION_URL)
    assert page.is_present(REGISTRATION_FIRST_NAME)


@allure.title('Проверка наличия кнопки подтверждения регистрации')
def test_button_clickable(browser):
    page = RegistrationPage(browser)
    page.open(RegistrationPage.REGISTRATION_URL)
    assert page.is_element_to_be_clickable(REGISTRATION_SUBMIT_BTN)


@allure.title('Валидация поля для ввода имени')
def test_visibility_of_firstname_input(browser):
    page = RegistrationPage(browser)
    page.open(RegistrationPage.REGISTRATION_URL)
    assert page.compare_result(plan="First Name",
                        result=page.get_element(REGISTRATION_FIRST_NAME_INPUT).get_attribute("placeholder"))


@allure.title('Проверка наличия ссылки для авторизации')
def test_link_of_login_page(browser):
    page = RegistrationPage(browser)
    page.open(RegistrationPage.REGISTRATION_URL)
    assert page.compare_result(plan=RegistrationPage.REGISTRATION_LINK_TEXT,
                        result=page.get_element(REGISTRATION_LINK_OF_LOGIN_PAGE).get_attribute("href"))
