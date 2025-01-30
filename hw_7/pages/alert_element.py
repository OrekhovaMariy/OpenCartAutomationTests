import allure

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AlertElements:
    def __init__(self, browser, success_alert):
        self.browser = browser
        self.alert = WebDriverWait(self.browser, 3).until(
            EC.visibility_of_element_located(success_alert))
        self.logger = browser.logger
        self.class_name = type(self).__name__

    @allure.step("ожидание элемента в уведомлении")
    def wait_for_element(self, locator, timeout=1):
        self.logger.info("%s: Waiting for element: %s" % (self.class_name, locator))
        return WebDriverWait(self.browser, timeout).until(EC.visibility_of_element_located(locator))
