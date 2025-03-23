import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step("открытие страницы авторизации пользователя")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("заполнение формы авторизации")
    def logining_in_account(self, mail_input, password_input, email, password, login_btn, my_account):
        self.logger.info("Logining in account")
        self.input_value(mail_input, email)
        self.input_value(password_input, password)
        self.click(login_btn)
        self.get_element(my_account)
        return self
