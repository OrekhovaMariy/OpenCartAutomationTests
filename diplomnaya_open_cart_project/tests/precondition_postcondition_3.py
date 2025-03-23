import allure
import requests
import pytest

from diplomnaya_open_cart_project.db_connection.db_class import DBConnection
from diplomnaya_open_cart_project.rest_api.api_requests import ApiRequests
from diplomnaya_open_cart_project.tests.precondition_postcondition_1 import login_as_admin


@allure.title('Получение api-token')
def get_api_token(browser):
    login_as_admin(browser)
    db_connection = DBConnection()
    db_connection.check_ip_in_system()
    result = db_connection.get_api_token()
    browser.logger.info("%s: Data base disconnecting" % (get_api_token.__name__))
    db_connection.db_disconnect()
    return ApiRequests(result).get_id_session()


@allure.title('Удаление товара из корзины')
def delete_product_cart(api_requests, cart_id):
    assert api_requests.remove_cart(key_cart=cart_id)[
               'success'] == "Success: You have modified your shopping cart!"
    cart = api_requests.check_product_cart()
    assert not cart['products']
