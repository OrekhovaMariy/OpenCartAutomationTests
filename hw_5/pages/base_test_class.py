from selenium.webdriver.support.wait import WebDriverWait
from hw_5.tests.conftest import browser


class BaseTest:
    def __init__(self, main_url):
        self.main_url = main_url

    def wait_for_element(self, browser, locator, timeout=4):
        browser.get(browser.url + self.main_url)
        return WebDriverWait(browser, timeout).until(locator)
