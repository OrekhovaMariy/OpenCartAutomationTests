import datetime
import os
from email.policy import default

import allure
import pytest
import logging
import requests

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FFOptions

from diplomnaya_open_cart_project.test_data.tests_data import BASE_URL


def pytest_addoption(parser):
    parser.addoption("--browser", "-B", action="store", default="chrome")
    parser.addoption("--url", "-U", action="store", default=BASE_URL)
    parser.addoption("--executor", "-E", action="store", default="172.22.34.61")
    parser.addoption("--vnc", action="store_true", default=True)
    parser.addoption("--log_level", action="store", default="DEBUG")
    parser.addoption("--api_ip", default="172.19.0.1")
    parser.addoption("--bv")


@pytest.fixture
def browser(request):
    browser = request.config.getoption("--browser")
    url = request.config.getoption("--url")
    executor = request.config.getoption("--executor")
    vnc = request.config.getoption("--vnc")
    log_level = request.config.getoption("--log_level")
    version = request.config.getoption("--bv")
    api_ip = request.config.getoption("--api_ip")

    executor_url = f"http://{executor}:4444/wd/hub"

    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger(request.node.name)
    log_file = f"logs/{request.node.name}.log"
    if not logger.handlers:
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(logging.Formatter('%(levelname)s %(message)s'))
        logger.addHandler(file_handler)
        logger.setLevel(level=log_level)

    logger.info("===> Test %s started at %s" % (request.node.name, datetime.datetime.now()))

    if browser == "chrome":
        options = ChromeOptions()
    elif browser == "firefox":
        options = FFOptions()
    else:
        raise ValueError("Browser name must be either 'chrome' or 'firefox'")

    caps = {
        "browserName": browser,
        "browserVersion": version,
        "acceptInsecureCerts": True,
        "selenoid:options":{
            "enableVNC": vnc,
        }
    }

    for k, v in caps.items():
        options.set_capability(k, v)

    driver = webdriver.Remote(
        command_executor=executor_url,
        options=options
    )

    driver.log_level = log_level
    driver.logger = logger
    driver.test_name = request.node.name
    driver.api_ip = api_ip

    driver.get(url)
    driver.url = url
    driver.maximize_window()

    def fin():
        driver.quit()
        logger.info("===> Test %s finished at %s" % (request.node.name, datetime.datetime.now()))

    request.addfinalizer(fin)

    return driver
