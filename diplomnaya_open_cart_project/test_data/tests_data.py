import random
from faker import Faker


BASE_URL = "http://172.17.0.1"
ALERT_SUCCESS_MODIFIED_PRODUCTS = "Success: You have modified products!"
ALERT_SUCCESS_MODIFIED_CUSTOMER = "Success: You have modified customers!"
SELECT_CUSTOMER_BY_EMAIL = ("SELECT * FROM bitnami_opencart.oc_customer WHERE oc_customer.email = ")
ID_SESSION_URL = BASE_URL + "/index.php?route=api/account/login"


class AdministrationPageData:
    ADMIN_URL = "/administration"
    LOGIN = "user"
    PASSWORD = "bitnami"


class RegistrationPageData:
    REGISTRATION_URL = "/en-gb?route=account/register"
    PASSWORD = "121maxa121"
    REGISTRATION_DANGEROUS_TEXT = "Warning: E-Mail Address is already registered!"

    def __init__(self):
        self.first_name = ""
        self.last_name = ""
        self.email = ""

    def create_customers_data(self):
        random_gender = random.choice(["MALE", "FEMALE"])
        fake = Faker("ru_RU")
        if random_gender == "FEMALE":
            self.last_name = fake.last_name_female()
        else:
            self.last_name = fake.last_name_male()
        if random_gender == "FEMALE":
            self.first_name = fake.first_name_female()
        else:
            self.first_name = fake.first_name_male()
        self.email = f"{self.last_name}{self.first_name[0]}@mail.ru"
