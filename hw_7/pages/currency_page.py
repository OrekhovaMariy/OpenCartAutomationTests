import allure

from hw_7.pages.base_page import BasePage


class CurrencyPage(BasePage):
    @allure.step("открытие страницы для смены валюты")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("получение наименования валюты по индексу в списке валют")
    def get_currency_name(self, currency_items_locator, index=0):
        self.logger.info("Get currency name %s by index = %s" % (currency_items_locator, index))
        return self.get_elements(currency_items_locator)[index].text

    @allure.step("переключение на валюту по индексу в списке валют")
    def click_currency(self, currency_items_locator, index=0):
        self.logger.info("Click currency %s by index = %s" % (currency_items_locator, index))
        if index == 0:
            self.click(currency_items_locator)
        else:
            self.get_elements(currency_items_locator)[index].click()
