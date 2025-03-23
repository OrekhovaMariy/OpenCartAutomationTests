import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage


class ShoppingCartPage(BasePage):
    @allure.step("открытие страницы корзина")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("изменение количества товара в корзине")
    def change_product_quantity_in_shopping_cart(self, quantity_input, quantity, update_btn, alert_modified):
        self.logger.info(f"Change product quantity in shopping cart to {quantity}")
        self.get_element(quantity_input).click()
        self.get_element(quantity_input).clear()
        self.input_value(quantity_input, quantity)
        self.click(update_btn)
        self.get_element(alert_modified)
        self.browser.refresh()
        assert self.get_element(quantity_input,10).get_attribute("value") == str(quantity)
        return self

    @allure.step("добавление товара в корзину")
    def remove_product_from_shopping_cart(self, remove_btn, empty_cart):
        self.logger.info("Remove product from shopping cart")
        self.click(remove_btn)
        self.get_element(empty_cart, 10)
        return self
