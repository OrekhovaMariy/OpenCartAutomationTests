import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage


class ProductPage(BasePage):
    @allure.step("открытие страницы продукта")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("добавление товара в избранное")
    def add_product_to_wish(self, product_name, product_cart, wish_btn, add_to_wish_list_alert,
                            wish_list_btn, my_wish_list):
        self.logger.info("Add product to wish")
        product_locator = (product_cart[0], f"{product_cart[1]}'{product_name}']")
        self.get_element(product_locator)
        self.click(wish_btn)
        self.get_element(add_to_wish_list_alert)
        self.browser.refresh()
        self.click(wish_list_btn, 10)
        self.get_element(my_wish_list)
        return self

    @allure.step("добавление товара в корзину")
    def add_product_to_shopping_cart(self, product_name, product_cart, add_to_shopping_cart_btn,
                                     add_to_shopping_cart_alert):
        self.logger.info("Add product to shopping cart")
        product_locator = (product_cart[0], f"{product_cart[1]}'{product_name}']")
        self.get_element(product_locator, 5)
        self.click(add_to_shopping_cart_btn, 5)
        self.get_element(add_to_shopping_cart_alert)
        self.browser.refresh()
        return self

    @allure.step("быстрая проверка корзины")
    def check_header_cart(self, header_cart_btn, product_name, product_name_in_header_cart, product_value_in_header_cart,
                          product_value):
        self.logger.info("Check header shopping cart")
        self.click(header_cart_btn)
        product_locator = (product_name_in_header_cart[0], f"{product_name_in_header_cart[1]}'{product_name}']")
        self.get_element(product_locator)
        assert self.get_element(product_value_in_header_cart).text == f"x {product_value}"

    @allure.step("открыть корзину")
    def open_shopping_cart(self, shopping_cart_btn, shopping_cart_link):
        self.logger.info("Open shopping cart")
        self.click(shopping_cart_btn)
        self.get_element(shopping_cart_link)
        return self
