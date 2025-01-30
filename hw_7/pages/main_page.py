import allure
from hw_7.pages.base_page import BasePage


class MainPage(BasePage):
    MAIN_TABLETS_LINK_TEXT = "http://localhost/en-gb/catalog/tablet"

    @allure.step("открытие")
    def open(self, path=""):
        self._open(self.browser.url + path)
