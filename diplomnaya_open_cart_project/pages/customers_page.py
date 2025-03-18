import allure
from diplomnaya_open_cart_project.pages.base_page import BasePage


class CustomersPage(BasePage):
    @allure.step("удаление пользователя")
    def select_customer(self, customer, customers, email_input, email, btn_filter, email_body):
        self.logger.info("Deleting customer")
        self.click(customer).click(customers)
        self.input_value(email_input, email)
        self.click(btn_filter)
        if self.get_element(email_body).text == email:
            return self
        else:
            raise ValueError
