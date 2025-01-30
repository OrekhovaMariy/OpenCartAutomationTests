import allure

from hw_7.pages.base_page import BasePage


class ProductPage(BasePage):
    PRODUCT_SMARTPHONE_URL = "/en-gb/product/smartphone/htc-touch-hd"
    PRODUCT_SMARTPHONE_LINK_TEXT = "http://localhost/en-gb/product/smartphone/htc-touch-hd"

    @allure.step("открытие")
    def open(self, path=""):
        self._open(self.browser.url + path)
