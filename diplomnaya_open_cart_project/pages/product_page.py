import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage, make_screenshot


class ProductPage(BasePage):
    @allure.step("открытие страницы продукта")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("добавление товара в избранное")
    def add_product_to_wish(self, product_name, product_cart, wish_btn, add_to_wish_list_alert,
                            wish_list_btn, my_wish_list):
        self.logger.info(f"Add product with product_name=%s to wish list" % product_name)
        try:
            product_locator = (product_cart[0], f"{product_cart[1]}'{product_name}']")
            self.get_element(product_locator)
            self.click(wish_btn)
            self.get_element(add_to_wish_list_alert)
            self.browser.refresh()
            self.click(wish_list_btn, 10)
            self.get_element(my_wish_list)
            self.logger.debug(f"Product added to wish list")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Product not added to wish list")

    @allure.step("добавление товара в корзину")
    def add_product_to_shopping_cart(self, product_name, product_cart, add_to_shopping_cart_btn,
                                     add_to_shopping_cart_alert):
        self.logger.info(f"Add product with name=%s to shopping cart" % product_name)
        try:
            product_locator = (product_cart[0], f"{product_cart[1]}'{product_name}']")
            self.get_element(product_locator, 5)
            self.click(add_to_shopping_cart_btn, 5)
            self.get_element(add_to_shopping_cart_alert)
            self.browser.refresh()
            self.logger.debug(f"Product added to shopping cart")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Product not added to shopping cart")

    @allure.step("быстрая проверка корзины")
    def check_header_cart(self, header_cart_btn, product_name, product_name_in_header_cart, product_value_in_header_cart,
                          product_value):
        self.logger.info("Check header shopping cart for existence of product with name=%s" % product_name)
        try:
            self.click(header_cart_btn)
            product_locator = (product_name_in_header_cart[0], f"{product_name_in_header_cart[1]}'{product_name}']")
            self.get_element(product_locator)
            assert self.get_element(product_value_in_header_cart).text == f"x {product_value}"
            self.logger.debug(f"Value checked")
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Product not check")

    @allure.step("открыть корзину")
    def open_shopping_cart(self, shopping_cart_btn, shopping_cart_link):
        self.logger.info("Open shopping cart")
        try:
            self.click(shopping_cart_btn)
            self.get_element(shopping_cart_link)
            self.logger.debug(f"Shopping cart opened")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Shopping cart not open")
