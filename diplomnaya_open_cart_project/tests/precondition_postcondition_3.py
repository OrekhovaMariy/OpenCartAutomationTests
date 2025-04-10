import allure
import logging

from diplomnaya_open_cart_project.db_connection.db_class import DBConnection
from diplomnaya_open_cart_project.rest_api.api_requests import ApiRequests
from diplomnaya_open_cart_project.tests.precondition_postcondition_1 import login_as_admin


@allure.title('Получение api-token')
def get_api_token(browser):
    logger = logging.getLogger(__name__)
    logger.info("Getting api_token")
    db_connection = DBConnection()
    db_connection.check_ip_in_system(browser.api_ip)
    result = db_connection.get_api_token()
    browser.logger.info("%s: Data base disconnecting" % (get_api_token.__name__))
    db_connection.db_disconnect()
    id_session = ApiRequests(result).get_id_session()
    with allure.step(f"id_session = {id_session}"):
        return ApiRequests(result).get_id_session()


@allure.title('Удаление товара из корзины')
def delete_product_cart(api_requests, cart_id):
    logger = logging.getLogger(__name__)
    logger.info(f"Delete through api product cart with id = {cart_id}")
    with allure.step(f"Delete through api product cart with id = {cart_id}"):
        assert api_requests.remove_cart(key_cart=cart_id)[
                   'success'] == "Success: You have modified your shopping cart!"
        cart = api_requests.check_product_cart()
        assert not cart['products']
        logger.debug("Product delete through api")

