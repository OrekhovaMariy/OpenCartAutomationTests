import datetime
import os
import random

import allure
import pytest
import logging
import requests

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FFOptions


def pytest_addoption(parser):
    parser.addoption("--browser", "-B", action="store", default="chrome")
    parser.addoption("--executor", "-U", action="store", default="127.0.0.1")
    parser.addoption("--log_level", action="store", default="INFO")
    parser.addoption("--vnc", action="store_true")
    parser.addoption("--bv")


log_map = {
    "DEBUG": logging.DEBUG,
    "INFO": logging.INFO
}


@pytest.fixture
def browser(request):
    browser = request.config.getoption("--browser")
    vnc = request.config.getoption("--vnc")
    executor = request.config.getoption("--executor")
    log_level = request.config.getoption("--log_level")
    version = request.config.getoption("--bv")

    executor_url = f"http://{executor}:4444/wd/hub"

    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger(request.node.name)
    file_handler = logging.FileHandler(f"logs/{request.node.name}.log")
    file_handler.setFormatter(logging.Formatter('%(levelname)s %(message)s'))
    logger.addHandler(file_handler)
    logger.setLevel(level=log_level)

    logger.info("===> Test %s started at %s" % (request.node.name, datetime.datetime.now()))

    if browser == "chrome":
        options = ChromeOptions()
    elif browser == "firefox":
        options = FFOptions()
    else:
        raise ValueError("Browser name must be either 'chrome', 'firefox' or 'edge'")

    caps = {
        "browserName": browser,
        "browserVersion": version,
        "selenoid:options": {
            "enableVNC": vnc,
            "name": os.getenv("BUILD_NUMBER", str(random.randint(9000, 10000))),
            "enableLog": log_level
        },
        "acceptInsecureCerts": True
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

    driver.maximize_window()

    def fin():
        driver.quit()
        logger.info("===> Test %s finished at %s" % (request.node.name, datetime.datetime.now()))

    request.addfinalizer(fin)

    driver.get(executor)
    driver.url = executor

    return driver

