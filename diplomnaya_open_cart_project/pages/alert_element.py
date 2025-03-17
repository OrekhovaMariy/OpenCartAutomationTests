import allure

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AlertElements:
    @allure.step("уведомление")
    def __init__(self, browser, success_alert):
        self.browser = browser
        self.alert = WebDriverWait(self.browser, 3).until(
            EC.visibility_of_element_located(success_alert))
        self.logger = browser.logger
        self.class_name = type(self).__name__
