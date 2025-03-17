import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage


class AdministrationPage(BasePage):
    @allure.step("открытие страницы администратора")
    def open(self, path=""):
        self._open(self.browser.url + path)

