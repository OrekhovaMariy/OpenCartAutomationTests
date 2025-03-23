import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

from diplomnaya_open_cart_project.tests.conftest import browser


class BasePage:
    def __init__(self, browser):
        self.browser = browser
        self.logger = browser.logger
        self.class_name = type(self).__name__

    def _open(self, url):
        self.logger.info("%s: Opening url: %s" % (self.class_name, url))
        return self.browser.get(url)

    @allure.step("получение элемента")
    def get_element(self, locator, timeout=3):
        # self.logger.info("%s: Get element: %s" % (self.class_name, locator))
        return WebDriverWait(self.browser, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step("получение элементов")
    def get_elements(self, locator, timeout=3):
        # self.logger.info("%s: Get elements: %s" % (self.class_name, locator))
        return WebDriverWait(self.browser, timeout).until(EC.visibility_of_all_elements_located(locator))

    @allure.step("клик по элементу")
    def click(self, locator: tuple, timeout=3):
        # self.logger.info("%s: Clicking element: %s" % (self.class_name, locator))
        ActionChains(self.browser).move_to_element(self.get_element(locator, timeout)).pause(0.5).click().perform()
        return self

    @allure.step("введение данных полностью")
    def input_value(self, locator: tuple, text: str, timeout=5):
        # self.logger.info("%s: Input value %s into %s" % (self.class_name, text, locator))
        self.get_element(locator, timeout).click()
        self.get_element(locator, timeout).clear()
        self.get_element(locator, timeout).send_keys(text)

    @allure.step("введение данных посимвольно")
    def input_value_by_symbol(self, locator: tuple, text: str, timeout=3):
        # self.logger.info("%s: Input value %s by symbol into %s" % (self.class_name, text, locator))
        self.get_element(locator, timeout).click()
        self.get_element(locator, timeout).clear()
        for l in text:
            self.get_element(locator, timeout).send_keys(l)

    @allure.step("сравнение фактического значения {result} с ожидаемым {plan}")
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
