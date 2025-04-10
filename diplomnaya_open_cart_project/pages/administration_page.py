import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage, make_screenshot


class AdministrationPage(BasePage):
    @allure.step("открытие страницы администратора")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("открытие страницы с товарами в админке")
    def open_admin_product_page(self, menu_catalog_locator, menu_product_locator):
        self.logger.info("Opening admin product page")
        try:
            self.click(menu_catalog_locator)
            self.click(menu_product_locator)
            self.logger.debug("Admin product page opened")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Admin product page not open")

    @allure.step("выбор товара для удаления")
    def select_product_for_delete(self, menu_catalog_locator, menu_product_locator, product_name_locator, filter_btn,
                                  check_box_locator, product_name):
        self.logger.info(f"Selecting product with product_name=%s for delete" % product_name)
        try:
            self.open_admin_product_page(menu_catalog_locator, menu_product_locator)
            self.input_value(product_name_locator, product_name)
            self.click(filter_btn)
            self.click(check_box_locator)
            self.logger.debug("Product for delete selected")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Product for delete not select")
