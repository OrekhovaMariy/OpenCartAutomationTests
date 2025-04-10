import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage, make_screenshot


class MainPage(BasePage):
    @allure.step("открытие главной страницы")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("поиск товара")
    def search_product(self, search_input, product_name, search_btn, search_result):
        self.logger.info(f"Search product by product_name=%s" % product_name)
        try:
            self.input_value(search_input, product_name)
            self.click(search_btn)
            search_locator = (search_result[0], f"{search_result[1]}'{product_name}']")
            self.click(search_locator, 10)
            self.logger.debug(f"Product found")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Product not found")
