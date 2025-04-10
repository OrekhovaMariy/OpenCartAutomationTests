import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage, make_screenshot


class WishListPage(BasePage):
    @allure.step("открытие списка избранного")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("проверка товара в избранном")
    def check_product_in_wish_list(self, product_name, product_in_wish_list):
        self.logger.info(f"Check product with name=%s in wish list" % product_name)
        try:
            product_locator = (product_in_wish_list[0], f"{product_in_wish_list[1]}'{product_name}']")
            self.get_element(product_locator)
            self.logger.debug(f"Product in wish list exist")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Product not check in wish list")

    @allure.step("удаление товара из избранного")
    def delete_product_from_wish_list(self, delete_product_from_wish_list, alert_success_delete, empty_wish_list):
        self.logger.info("Deleting product from wish list")
        try:
            self.click(delete_product_from_wish_list)
            self.get_element(alert_success_delete)
            self.get_element(empty_wish_list)
            self.logger.info("Delete product from wish list was success")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Product not delete from wish list")