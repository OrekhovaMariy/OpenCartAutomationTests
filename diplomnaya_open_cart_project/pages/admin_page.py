import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage


class AdminPage(BasePage):
    ADMIN_URL = "/administration"
    LOGIN = "user"
    PASSWORD = "bitnami"

    @allure.step("открытие страницы администратора")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("авторизация на странице админа")
    def logining_in_admin_page(self, username_input, password_input, username, password, submit_btn):
        self.logger.info(
            "Logining in admin_page with username = %s, password = %s" % (username, password))
        self.input_value(username_input, username)
        self.input_value(password_input, password)
        self.click(submit_btn)
        return self
