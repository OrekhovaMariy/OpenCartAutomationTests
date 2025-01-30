import allure

from hw_7.pages.base_page import BasePage


class RegistrationPage(BasePage):
    REGISTRATION_URL = "/en-gb?route=account/register"
    REGISTRATION_LINK_TEXT = "http://localhost/en-gb?route=account/login"

    @allure.step("открытие")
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
