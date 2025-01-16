from selenium.webdriver.common.by import By
from hw_6.pages.base_page import BasePage


class CurrencyPage(BasePage):
    def get_currency_name(self, currency_items_locator, index=0):
        return self.get_elements(currency_items_locator)[index].text

    def click_currency(self, currency_items_locator, index=0):
        if index == 0:
            self.click(currency_items_locator)
        else:
            self.get_elements(currency_items_locator)[index].click()
