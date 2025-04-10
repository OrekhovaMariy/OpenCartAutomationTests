import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage, make_screenshot


class LoginPage(BasePage):
    @allure.step("открытие страницы авторизации пользователя")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("заполнение формы авторизации")
    def logining_in_account(self, mail_input, password_input, email, password, login_btn, my_account):
        self.logger.info(f"Logining in account with email = %s" % email)
        try:
            self.input_value(mail_input, email)
            self.input_value(password_input, password)
            self.click(login_btn)
            self.get_element(my_account, 7)
            self.logger.debug(f"Success logining!")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Falled logining")

    @allure.step("выйти из аккаунта")
    def logout(self, my_account, logout_btn, logout_page):
        self.logger.info(f"Logout")
        try:
            self.click(my_account).click(logout_btn)
            self.get_element(logout_page)
            self.logger.debug(f"Success logout")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Falled logout")
