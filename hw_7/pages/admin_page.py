import allure
from hw_7.pages.base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class AdminPage(BasePage):
    ADMIN_URL = "/administration"
    ADMIN_PAGE_URL = "/administration/index.php?route=common/dashboard&user_token="
    ADMIN_LINK_TEXT = "https://www.open-cart.com" # correct link = "https://www.opencart.com"
    ADMIN_IMG_CRS = "http://172.17.0.1/administration/view/image/logo.png"
    PRODUCT_NAME = "Smartphone"
    MODEL = "u-1125"
    SEO = "smartphone_u_1125"
    LOGIN = "user"
    PASSWORD = "bitnami"

    @allure.step("открытие страницы администратора")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("авторизация на странице админа")
    def logining_in_admin(self, username_input, password_input, username, password, submit_btn):
        self.logger.info(
            "Logining in admin with username = %s, password = %s" % (username, password))
        self.input_value(username_input, username)
        self.input_value(password_input, password)
        self.click(submit_btn)
        return self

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

    # @allure.step("search_customers_in_main_menu")
    # def search_customers_in_main_menu(self):
    #     ActionChains(self.browser).move_to_element(self.get_element((By.XPATH, "//*[@id='menu-customer'] //*[text()=' Customers']"))).pause(0.3).click().perform()
    #     WebDriverWait(self.browser, 10).until(EC.text_to_be_present_in_element_attribute((By.XPATH, "//*[@id='menu-customer'] //*[text()=' Customers']"),
    #                                                     "aria-expanded", "true"))
    #     return self
    #
    # @allure.step("open_customer_list")
    # def open_customer_list(self):
    #     ActionChains(self.browser).move_to_element(self.get_element((By.XPATH, "//*[@id='collapse-5'] //*[text()='Customers']"))).pause(
    #         0.3).click().perform()
    #     assert self.get_element((By.XPATH, "//div[text()=' Customer List']")), 'Не удалось открыть список покупателей'
    #     return self

    @allure.step("выбор товара для удаления")
    def select_product_for_delete(self, menu_catalog_locator, menu_product_locator, product_name_locator, filter_btn,
                                  check_box_locator):
        self.logger.info("Selecting product for delete")
        self.open_admin_product_page(menu_catalog_locator, menu_product_locator)
        self.input_value(product_name_locator, self.PRODUCT_NAME)
        self.click(filter_btn)
        self.click(check_box_locator)
