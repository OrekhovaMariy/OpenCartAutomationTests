import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from diplomnaya_open_cart_project.pages.base_page import BasePage


class CustomersPage(BasePage):
    @allure.step("удаление пользователя")
    def select_customer(self, customer, customers, email_input, email, btn_filter, email_body):
        self.logger.info("Selecting customer")
        WebDriverWait(self.browser, 3).until(EC.element_to_be_clickable(customer)).click()
        WebDriverWait(self.browser, 3).until(EC.element_to_be_clickable(customers)).click()
        self.input_value(email_input, email)
        self.click(btn_filter)
        if self.get_element(email_body).text == email:
            return self
        else:
            raise ValueError
