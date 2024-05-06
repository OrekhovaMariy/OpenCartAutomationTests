from selenium.webdriver.common.by import By


def test_google_1(driver):
    driver.get("https://google.com")
    driver.find_element(By.NAME, "q")
    assert driver.title == "Google"


def test_google_2(driver):
    driver.get("https://google.com")
    driver.find_element(By.NAME, "q")
    assert driver.title == "Google"


def test_ya_1(driver):
    driver.get("https://ya.ru")
    driver.find_element(By.NAME, "text")
    assert driver.title == "Яндекс"


def test_ya_2(driver):
    driver.get("https://ya.ru")
    driver.find_element(By.NAME, "text")
    assert driver.title == "Яндекс"


def test_google_3(driver):
    driver.get("https://google.com")
    driver.find_element(By.NAME, "q")
    assert driver.title == "Google"


def test_ya_3(driver):
    driver.get("https://ya.ru")
    driver.find_element(By.NAME, "text")
    assert driver.title == "Яндекс"
