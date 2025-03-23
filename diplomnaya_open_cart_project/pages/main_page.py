import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("открытие главной страницы")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("поиск товара")
    def search_product(self, search_input, product_name, search_btn, search_result):
        self.logger.info("Search product")
        self.input_value(search_input, product_name)
        self.click(search_btn)
        search_locator = (search_result[0], f"{search_result[1]}'{product_name}']")
        self.click(search_locator, 10)
        return self

    @allure.step("выйти из аккаунта")
    def logout(self, my_account, logout_btn, logout_page):
        self.click(my_account).click(logout_btn)
        self.get_element(logout_page)
        return self
