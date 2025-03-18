from selenium.webdriver.common.by import By


ALERT = (By.XPATH, "//div[@id='container']/..//div[@id='alert']")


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
    REGISTRATION_SUCCESS_ADDING = (By.XPATH, "//h1[text()='Your Account Has Been Created!']")


class CustomerPageLocator:
    CUSTOMER = (By.XPATH, "//li[@id='menu-system']")
    CUSTOMERS = (By.XPATH, "//ul[@id='collapse-5'] //*[text()='Customers']")
    EMAIL_INPUT = (By.XPATH, "//input[@id='input-email']")
    BUTTON_FILTER = (By.XPATH, "//button[@id='button-filter']")
    EMAIL_BODY = (By.XPATH, "//tbody/tr/td[3]")
    CHECK_BOX_CUSTOMER = (By.XPATH, "//input[@name='selected[]']")
    BUTTON_DELETE = (By.XPATH, "//button[@data-bs-original-title='Delete']")
