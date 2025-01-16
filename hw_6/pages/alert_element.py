from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AlertElements:
    def __init__(self, browser, success_alert):
        self.browser = browser
        self.alert = WebDriverWait(self.browser, 3).until(
            EC.visibility_of_element_located(success_alert))

    def wait_for_element(self, locator, timeout=1):
        return WebDriverWait(self.browser, timeout).until(EC.visibility_of_element_located(locator))
