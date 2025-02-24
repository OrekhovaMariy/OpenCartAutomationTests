import allure
from hw_7.pages.base_page import BasePage


class MainPage(BasePage):
    MAIN_TABLETS_LINK_TEXT = "http://172.28.60.97/en-gb/catalog/tablet"

    @allure.step("открытие главной страницы")
    def open(self, path=""):
        self._open(self.browser.url + path)
