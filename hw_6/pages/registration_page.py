from hw_6.pages.base_page import BasePage
from hw_6.pages.urls_of_pages import REGISTRATION_URL


class RegistrationPage(BasePage):

    def filling_form(self, firstname_input, lastname_input, mail_input, password_input, firstname, lastname, email, password):
        self.browser.get(self.browser.url + REGISTRATION_URL)
        self.input_value(firstname_input, firstname)
        self.input_value(lastname_input, lastname)
        self.input_value(mail_input, email)
        self.input_value(password_input, password)
        return self
