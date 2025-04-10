import allure
import logging
import requests

from diplomnaya_open_cart_project.test_data.tests_data import (ID_SESSION_URL, ADD_PRODUCT_TO_CART_URL, DEFAULT_USER,
                                                               GET_PRODUCT_CART_URL, REMOVE_PRODUCT_CART_URL,
                                                               EDIT_PRODUCT_CART_URL)


class ApiRequests:
    def __init__(self, api_token):
        """АПИ запросы"""
        self.api_token = api_token
        self.logger = logging.getLogger(__name__)

    def get_id_session(self):
        payload = {'username': {DEFAULT_USER},
                   'key': self.api_token}
        self.logger.info(f'Getting id session for user = {DEFAULT_USER} '
                         f'with api_token = {self.api_token}')
        result = requests.request("POST", ID_SESSION_URL, data=payload).json()['api_token']
        self.logger.info(f'ID session = {result}')
        with allure.step(f'ID session = {result}'):
            return result

    def add_product_to_cart(self, product_id, quantity):
        self.logger.info(f'Add product with id = %s, quantity = %s  to cart' % (product_id, quantity))
        with allure.step(f'Add product with id = %s, quantity = %s  to cart' % (product_id, quantity)):
            url = ADD_PRODUCT_TO_CART_URL + self.api_token
            payload = {'product_id': product_id,
                       'quantity': quantity}
            response = requests.request("POST", url, data=payload)
            return response.json()

    def check_product_cart(self):
        self.logger.info(f'Check product cart for user with api_token = %s' % self.api_token)
        with allure.step(f'Check product cart for user with api_token = %s' % self.api_token):
            url = GET_PRODUCT_CART_URL + self.api_token
            response = requests.request("POST", url)
            return response.json()

    def edit_product_cart(self, key_cart, quantity):
        self.logger.info(f'Edit product cart with key_cart = %s, new quantity = %s' % (key_cart, quantity))
        with allure.step(f'Edit product cart with key_cart = %s, new quantity = %s' % (key_cart, quantity)):
            url = EDIT_PRODUCT_CART_URL + self.api_token
            payload = {'key': key_cart,
                       'quantity': quantity}
            response = requests.request("POST", url, data=payload)
            return response.json()

    def remove_cart(self, key_cart):
        self.logger.info(f'Remove cart with key_cart = %s' % key_cart)
        with allure.step(f'Remove cart with key_cart = %s' % key_cart):
            url = REMOVE_PRODUCT_CART_URL + self.api_token
            payload = {'key': key_cart}
            response = requests.request("POST", url, data=payload)
            return response.json()