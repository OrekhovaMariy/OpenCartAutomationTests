import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        default="chrome",
    )
    parser.addoption("--executor", default="127.0.0.1")


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    executor = request.config.getoption("--executor")
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.set_capability()
    driver = webdriver.Remote(
        command_executor=f'http://{executor}:4444/wd/hub',
        options=options
    )
    yield driver
    driver.quit()
