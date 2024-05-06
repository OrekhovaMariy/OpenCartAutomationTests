import json

import pytest

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService


# https://github.com/SeleniumHQ/selenium/wiki/Logging

@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    options.set_capability('goog:loggingPrefs', {
        'browser': 'ALL',
        'performance': 'ALL',
        'driver': 'ALL'
    })
    service = ChromeService()
    _driver = webdriver.Chrome(service=service, options=options)

    request.addfinalizer(_driver.quit)
    return _driver


def test_logging_browser(driver):
    # driver.get('https://demo.opencart.com/')
    driver.get('https://demo.opencart.com/admin')

    driver.execute_script("console.warn('Here is the WARNING message!')")
    driver.execute_script("console.error('Here is the ERROR message!')")
    driver.execute_script("console.log('Here is the LOG message!')")
    driver.execute_script("console.info('Here is the INFO message!')")

    print(driver.log_types)

    with open("../../../lesson 20/lesson_20/browser/browser.json", "w+") as f:
        f.write(json.dumps(driver.get_log("browser"), indent=4, ensure_ascii=False))

    with open("../../../lesson 20/lesson_20/browser/driver.json", "w+") as f:
        f.write(json.dumps(driver.get_log("driver"), indent=4, ensure_ascii=False))
