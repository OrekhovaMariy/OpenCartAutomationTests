from selenium.webdriver.common.by import By


# The class `RegistrationSheet` defines locators for title of sheet, label of first name input, first name input,
# login page link and submit button.
class RegistrationSheet:
    REGISTRATION_URL = "/en-gb?route=account/register"
    TITLE_OF_REGISTRATION_SHEET_TEXT = "Register Account"
    FIRSTNAME_INPUT_TEXT = "First Name"
    TITLE_OF_REGISTRATION_SHEET = (By.XPATH, "//*[@id='content']/h1")
    LABEL_FIRSTNAME_INPUT = (By.CSS_SELECTOR, "label[for=input-firstname]")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FIRSTNAME_INPUT = (By.CSS_SELECTOR, "input[name=firstname]")
    LOGIN_PAGE_LINK = (By.XPATH, "//*[text()='login page']")
    LINK_TEXT = "http://localhost/en-gb?route=account/login"
