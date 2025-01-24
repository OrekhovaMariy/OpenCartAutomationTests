from hw_6.pages.base_page import BasePage


class CatalogSmartphonePage(BasePage):
    BASE_LINK = "http://localhost"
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
    def __init__(self, browser):
        super().__init__(browser)
        self.browser.get(self.browser.url + self.CATALOG_SMARTPHONE_URL)