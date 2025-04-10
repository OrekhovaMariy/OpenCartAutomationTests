import allure

from diplomnaya_open_cart_project.pages.base_page import BasePage, make_screenshot


class CustomersPage(BasePage):
    @allure.step("открытие страницы пользователей")
    def open(self, path=""):
        self._open(self.browser.url + path)

    @allure.step("открытие страницы с пользователями в админке")
    def open_admin_customer_page(self, menu_catalog_locator, menu_customer_locator):
        self.logger.info("Opening admin customer page")
        try:
            self.click(menu_catalog_locator)
            self.click(menu_customer_locator)
            self.logger.debug("Admin customer page opened")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Admin customer page not open")

    @allure.step("поиск пользователя в админке")
    def find_customer(self, filter_email_input, email, filter_btn, email_fild):
        self.logger.info(f"Searching customer by email=%s" % email)
        try:
            self.input_value(filter_email_input, email)
            self.click(filter_btn)
            email_locator = (email_fild[0], f"{email_fild[1]}'{email}']")
            self.get_element(email_locator, 10)
            self.logger.debug("Customer was find in admin page")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Customer was not find in admin page")

    @allure.step("изменить email пользователя в админке")
    def change_email_customer(self, email_input, new_email, save_btn, success_alert):
        self.logger.info(f"Сhange email customer on new=%s" % new_email)
        try:
            self.input_value(email_input, new_email)
            self.click(save_btn)
            self.get_element(success_alert, 10)
            self.logger.debug(f"Customer email changed to new")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Customer email was not change")

    @allure.step("изменить password пользователя в админке")
    def change_password_customer(self, password_input, confirm_password_input, new_password, save_btn, success_alert):
        self.logger.info(f"Сhange password of customer on new=%s" % new_password)
        try:
            self.input_value(password_input, new_password)
            self.input_value(confirm_password_input, new_password)
            self.click(save_btn)
            self.get_element(success_alert, 10)
            self.logger.debug(f"Customer password changed to new")
            return self
        except TimeoutError:
            make_screenshot(self.browser, self.__name__, "Customer password was not change")
