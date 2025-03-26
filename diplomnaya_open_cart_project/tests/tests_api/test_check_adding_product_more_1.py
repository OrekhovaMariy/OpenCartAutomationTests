from weakref import finalize

import allure
import random

from diplomnaya_open_cart_project.tests.precondition_postcondition_3 import get_api_token, delete_product_cart
from diplomnaya_open_cart_project.tests.precondition_postcondition_2 import add_new_product
from diplomnaya_open_cart_project.test_data.tests_data import AdministrationPageData
from diplomnaya_open_cart_project.rest_api.api_requests import ApiRequests
from diplomnaya_open_cart_project.db_connection.db_class import DBConnection


@allure.feature('АПИ тесты')
@allure.story('Проверка работы корзины')
@allure.title('Проверка отображения товара в корзине, количество которого больше 1')
def test_check_adding_product_more_than_1(browser, add_new_product, quantity=1):
    api_token =  get_api_token(browser)
    DBConnection().set_product_value(product_model=AdministrationPageData.MODEL, value=quantity + 1)
    products = DBConnection().get_products_with_value_more_than_value(quantity)
    DBConnection().db_disconnect()
    if len(products) > 1:
        product_id = random.randrange(0, len(products))
        product = products[product_id][0]
    else:
        product = products[0][0]
    api_request = ApiRequests(api_token)
    if api_request.add_product_to_cart(product_id=product, quantity="1")[
        'success'] == "Success: You have modified your shopping cart!":
        cart1 = api_request.check_product_cart()
        assert not 'error' in cart1
        cart_id = cart1['products'][0]['cart_id']
        assert cart1['products'][0]['product_id'] == str(product)
        assert cart1['products'][0]['quantity'] == '1'

        if api_request.edit_product_cart(key_cart=cart_id, quantity="2")[
            'success'] == "Success: You have modified your shopping cart!":
            cart2 = api_request.check_product_cart()
            assert not 'error' in cart2
            assert cart2['products'][0]['product_id'] == str(product)
            assert cart2['products'][0]['quantity'] == '2'
        else:
            raise AssertionError("Cart haven't been edited")
    else:
        raise AssertionError ("Product haven't been added to cart")

    finalize(browser, delete_product_cart, api_requests=api_request, cart_id=cart_id)