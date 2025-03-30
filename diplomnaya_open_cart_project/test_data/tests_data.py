import random
from faker import Faker


BASE_URL = "http://172.22.34.61"
ID_SESSION_URL = BASE_URL + "/index.php?route=api/account/login"
ADD_PRODUCT_TO_CART_URL = BASE_URL + "/index.php?route=api/sale/cart.add&api_token="
GET_PRODUCT_CART_URL = BASE_URL + "/index.php?route=api/sale/cart&api_token="
EDIT_PRODUCT_CART_URL = BASE_URL + "/index.php?route=api/sale/cart.edit&api_token="
REMOVE_PRODUCT_CART_URL = BASE_URL + "/index.php?route=api/sale/cart.remove&api_token="
DEFAULT_USER = 'Default'
LOGIN_URL = "/en-gb?route=account/login"
MAIN_URL = "/en-gb?route=common/home"


class AdministrationPageData:
    ADMIN_URL = "/administration"
    LOGIN = "user"
    PASSWORD = "bitnami"
    PRODUCT_NAME = "Smartphone"
    MODEL = "u-1125"
    SEO = "smartphone_u_1125"


class DataBaseRequests:
    CHECKING_IP_BY_SELECT = "SELECT ip FROM bitnami_opencart.oc_api_ip"
    INSERT_IP = "INSERT INTO bitnami_opencart.oc_api_ip(api_ip_id, api_id, ip) VALUES(1, 1, '172.19.0.1')"
    GET_API_KEY = f"SELECT oc_api.`key` FROM bitnami_opencart.oc_api WHERE username = '{DEFAULT_USER}'"
    PRODUCTS_WITH_VALUE = ("SELECT prod.product_id FROM bitnami_opencart.oc_product as prod LEFT JOIN "
                        "bitnami_opencart.oc_product_option opo ON prod.product_id = opo.product_id "
                        "WHERE opo.product_id is NULL AND prod.quantity = ")
    PRODUCTS_VALUE_MORE_THAN = ("SELECT prod.product_id FROM bitnami_opencart.oc_product as prod LEFT "
                             "JOIN bitnami_opencart.oc_product_option opo ON prod.product_id = opo.product_id "
                             "WHERE opo.product_id is NULL AND prod.quantity > ")
    DELETE_CUSTOMER_BY_EMAIL = "DELETE FROM bitnami_opencart.oc_customer WHERE email = "
    SET_PRODUCT_VALUE_1 = "UPDATE bitnami_opencart.oc_product SET quantity = "
    SET_PRODUCT_VALUE_2 = " WHERE model = "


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
        self.email = f"autotest{random.randrange(10000000,99999999)}@mail.ru"
