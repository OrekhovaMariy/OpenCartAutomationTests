from hw_6.pages.base_page import BasePage


class ProductPage(BasePage):
    PRODUCT_SMARTPHONE_URL = "/en-gb/product/smartphone/htc-touch-hd"
    PRODUCT_SMARTPHONE_LINK_TEXT = "http://localhost/en-gb/product/smartphone/htc-touch-hd"
    def __init__(self, browser):
        super().__init__(browser)
        self.browser.get(self.browser.url + self.PRODUCT_SMARTPHONE_URL)
