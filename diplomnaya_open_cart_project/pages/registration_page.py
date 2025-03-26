import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage, make_screenshot


class RegistrationPage(BasePage):
    @allure.step("открытие страницы регистрации пользователя")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("заполнение формы регистрации")
    def filling_form(self, first_name_input, last_name_input, mail_input,
                     password_input, first_name, last_name, email, password):
        self.logger.info("Filling registration form")
        try:
            self.input_value(first_name_input, first_name)
            self.input_value(last_name_input, last_name)
            self.input_value(mail_input, email)
            self.input_value(password_input, password)
            self.logger.debug(f"Form filled")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Registration form not fill")
