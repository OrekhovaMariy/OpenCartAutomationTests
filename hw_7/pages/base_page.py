import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException

from hw_7.tests.conftest import browser


class BasePage:
    def __init__(self, browser):
        self.browser = browser
        self.logger = browser.logger
        self.class_name = type(self).__name__

    def _open(self, url):
        self.logger.info("%s: Opening url: %s" % (self.class_name, url))
        return self.browser.get(url)

    @allure.step("Найти элемент")
    def get_element(self, locator, timeout=3):
        self.logger.info("%s: Get element: %s" % (self.class_name, locator))
        return WebDriverWait(self.browser, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step("Найти элементы")
    def get_elements(self, locator, timeout=3):
        self.logger.info("%s: Get elements: %s" % (self.class_name, locator))
        return WebDriverWait(self.browser, timeout).until(EC.visibility_of_all_elements_located(locator))

    @allure.step("Клик по элементу")
    def click(self, locator: tuple):
        self.logger.info("%s: Clicking element: %s" % (self.class_name, locator))
        ActionChains(self.browser).move_to_element(self.get_element(locator)).pause(0.3).click().perform()
        return self

    @allure.step("Введение данных в поле")
    def input_value(self, locator: tuple, text: str):
        self.logger.info("%s: Input value %s into %s" % (self.class_name, text, locator))
        self.get_element(locator).click()
        self.get_element(locator).clear()
        for l in text:
            self.get_element(locator).send_keys(l)

    @allure.step("Проверка, что в атрибуте {atr_name} элемента по локатору {locator} имеется текст {atr_value}")
    def is_text_to_be_present_in_element_attribute(self, locator, atr_name, atr_value, timeout=3):
        try:
            self.logger.info("%s: Check text to be present in element attribute: "
                              "\n-locator - %s"
                              "\n-attribute name - %s"
                              "\n-attribute value - %s" % (self.class_name, locator, atr_name, atr_value))
            return WebDriverWait(self.browser, timeout).until(EC.text_to_be_present_in_element_attribute(locator,
                                                        atr_name, atr_value))
        except TimeoutException:
            allure.attach(
                body=self.browser.get_screenshot_as_png(),
                name="screenshot_image",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError

    @allure.step("Проверка, что элемент по локатору {locator} можно кликнуть")
    def is_element_to_be_clickable(self, locator, timeout=3):
        try:
            self.logger.info("%s: Check element to be clickable: %s" % (self.class_name, locator))
            return WebDriverWait(self.browser, timeout).until(EC.element_to_be_clickable(locator))
        except TimeoutException:
            allure.attach(
                body=self.browser.get_screenshot_as_png(),
                name="screenshot_image",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError

    @allure.step("Проверка, что в элементе по локатору {locator} имеется текст {atr_value}")
    def is_text_to_be_present_in_element(self, locator, atr_value, timeout=3):
        try:
            self.logger.info("%s: Check text to be present in element:"
                             "\n-locator - %s"
                             "\n-attribute value - %s" % (self.class_name, locator, atr_value))
            return WebDriverWait(self.browser, timeout).until(EC.text_to_be_present_in_element(locator, atr_value))
        except TimeoutException:
            allure.attach(
                body=self.browser.get_screenshot_as_png(),
                name="screenshot_image",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError

    @allure.step("Проверка, что локатор {locator} имеется на странице")
    def is_present(self, locator, timeout=3):
        try:
            self.logger.info(f"Check if {locator} is present")
            return WebDriverWait(self.browser, timeout).until(EC.visibility_of_all_elements_located(locator))
        except TimeoutException:
            allure.attach(
                body=self.browser.get_screenshot_as_png(),
                name="screenshot_image",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError

    @allure.step("Сравнение фактического значения {result} и планового {plan}")
    def compare_result(self, result, plan):
        if plan != result:
            allure.attach(
                body=self.browser.get_screenshot_as_png(),
                name="screenshot_image",
                attachment_type=allure.attachment_type.PNG
            )
            raise AssertionError
        else:
            return True
