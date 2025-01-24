from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

from hw_6.tests.conftest import browser


class BasePage:
    def __init__(self, browser):
        self.browser = browser

    def _text_xpath(self, text):
        return f"//*[text()='{text}']"

    def get_element(self, locator, timeout=3):
        return WebDriverWait(self.browser, timeout).until(EC.visibility_of_element_located(locator))

    def get_elements(self, locator, timeout=3):
        return WebDriverWait(self.browser, timeout).until(EC.visibility_of_all_elements_located(locator))

    def check_element_to_be_clickable(self, locator, timeout=3):
        return WebDriverWait(self.browser, timeout).until(EC.element_to_be_clickable(locator))

    def check_text_to_be_present_in_element_attribute(self, locator, atr_name, atr_value, timeout=3):
        return WebDriverWait(self.browser, timeout).until(EC.text_to_be_present_in_element_attribute(locator,
                                                    atr_name, atr_value))

    def check_text_to_be_present_in_element(self, locator, atr_value, timeout=3):
        return WebDriverWait(self.browser, timeout).until(EC.text_to_be_present_in_element(locator, atr_value))

    def click(self, locator: tuple):
        ActionChains(self.browser).move_to_element(self.get_element(locator)).pause(0.3).click().perform()
        return self

    def input_value(self, locator: tuple, text: str):
        self.get_element(locator).click()
        self.get_element(locator).clear()
        for l in text:
            self.get_element(locator).send_keys(l)
