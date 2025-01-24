from hw_6.pages.base_page import BasePage


class MainPage(BasePage):
    MAIN_TABLETS_LINK_TEXT = "http://localhost/en-gb/catalog/tablet"
    def __init__(self, browser):
        super().__init__(browser)
