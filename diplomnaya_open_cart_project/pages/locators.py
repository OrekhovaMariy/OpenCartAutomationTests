from selenium.webdriver.common.by import By


class AdminPageLocator:
    USER_NAME = (By.CSS_SELECTOR, "#input-username")
    USER_PASSWORD = (By.NAME, "password")
    ADMIN_SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
