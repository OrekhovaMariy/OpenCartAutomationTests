from selenium.webdriver.common.by import By


class AdministrationPageLocator:
    USER_NAME = (By.CSS_SELECTOR, "#input-username")
    USER_PASSWORD = (By.NAME, "password")
    ADMIN_SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")


class RegistrationPageLocator:
    REGISTRATION_FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[name=firstname]")
    REGISTRATION_LAST_NAME_INPUT = (By.XPATH, "//input[@name='lastname']")
    REGISTRATION_MAIL_INPUT = (By.XPATH, "//input[@name='email']")
    REGISTRATION_PASSWORD_INPUT = (By.XPATH, "//input[@name='password']")
    REGISTRATION_AGREE_CHECKBOX = (By.XPATH, "//input[@name='agree']")
    REGISTRATION_SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    REGISTRATION_SUCCESS_ADDING = (By.LINK_TEXT, "Your Account Has Been Created!")

