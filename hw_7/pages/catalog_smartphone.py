import allure

from hw_7.pages.base_page import BasePage


class CatalogSmartphonePage(BasePage):
    BASE_LINK = "http://172.28.60.97"
    CATALOG_SMARTPHONE_URL = "/en-gb/catalog/smartphone"
    CATALOG_SMARTPHONE_LINK_TEXT = "/en-gb/catalog/smartphone"
    CATALOG_SMARTPHONE_LIST_LINK_TEXT = [f"{BASE_LINK}/en-gb/catalog/desktops",
                                         f"{BASE_LINK}/en-gb/catalog/laptop-notebook",
                                         f"{BASE_LINK}/en-gb/catalog/component",
                                         f"{BASE_LINK}/en-gb/catalog/tablet",
                                         f"{BASE_LINK}/en-gb/catalog/software",
                                         f"{BASE_LINK}/en-gb/catalog/smartphone",
                                         f"{BASE_LINK}/en-gb/catalog/cameras",
                                         f"{BASE_LINK}/en-gb/catalog/mp3-players"]

    @allure.step("открытие страницы с каталогом")
    def open(self, path=""):
        self._open(self.browser.url + path)