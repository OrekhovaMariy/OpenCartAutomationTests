import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage


class AdministrationPage(BasePage):
    @allure.step("открытие страницы администратора")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("поиск карточки товара по индексу")
    def get_tab_cart_name(self, tab_list_locator, index=0):
        self.logger.info("Getting tab cart name %s by index %s" % (tab_list_locator, index))
        return self.get_elements(tab_list_locator)[index].text

    @allure.step("открытие карточки по индексу")
    def click_tab_cart(self, tab_list_locator, index=0):
        self.logger.info("Clicking tab cart %s by index %s" % (tab_list_locator, index))
        if index == 0:
            self.click(tab_list_locator)
        else:
            self.get_elements(tab_list_locator)[index].click()

    @allure.step("открытие страницы с товарами в админке")
    def open_admin_product_page(self, menu_catalog_locator, menu_product_locator):
        self.logger.info("Opening admin product page")
        self.click(menu_catalog_locator)
        self.click(menu_product_locator)

    @allure.step("выбор товара для удаления")
    def select_product_for_delete(self, menu_catalog_locator, menu_product_locator, product_name_locator, filter_btn,
                                  check_box_locator, product_name):
        self.logger.info("Selecting product for delete")
        self.open_admin_product_page(menu_catalog_locator, menu_product_locator)
        self.input_value(product_name_locator, product_name)
        self.click(filter_btn)
        self.click(check_box_locator)
