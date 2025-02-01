import allure

from hw_7.pages.base_page import BasePage


class RegistrationPage(BasePage):
    REGISTRATION_URL = "/en-gb?route=account/register"
    REGISTRATION_LINK_TEXT = "http://172.28.60.97/en-gb?route=account/login"
    REGISTRATION_SUCCESS_TEXT = "Your Account Has Been Created!"
    REGISTRATION_DANGEROUS_TEXT = "Warning: E-Mail Address is already registered!"
    FIRSTNAME = "mary"
    LASTNAME = "orekh"
    EMAIL = "mar@mail.ru"
    PASSWORD = "121121"

    @allure.step("открытие страницы регистрации")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("заполнение формы регистрации")
    def filling_form(self, firstname_input, lastname_input, mail_input,
                     password_input, firstname, lastname, email, password):
        self.logger.info("Filling registration form")
        self.input_value(firstname_input, firstname)
        self.input_value(lastname_input, lastname)
        self.input_value(mail_input, email)
        self.input_value(password_input, password)
        return self
