from selenium.webdriver.common.by import By


# The class `LoginAdmin` defines locators for username input, password input, submit button, OpenCart
# link, and image in header.
class LoginAdmin:
    ADMIN_URL = "/administration"
    IMG_ALT = "OpenCart"
    IMG_CRS = "http://localhost/administration/view/image/logo.png"
    LINK_TEXT = "https://www.opencart.com"
    USERNAME_INPUT = (By.CSS_SELECTOR, "#input-username")
    PASSWORD_INPUT = (By.NAME, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    OPENCART_LINK = (By.XPATH, "//*[text()='OpenCart']")
    TITLE_TEXT = (By.TAG_NAME, "img")
