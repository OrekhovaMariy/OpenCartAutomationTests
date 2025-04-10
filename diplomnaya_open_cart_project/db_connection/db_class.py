import allure
import mysql.connector as mariadb
import logging
from mysql.connector import Error

from diplomnaya_open_cart_project.test_data.tests_data import DataBaseRequests


class DBConnection:
    INFO_DB = {"database": "bitnami_opencart", "user": "bn_opencart",
                "host": "172.25.140.140", "port": "3306", "collation": "utf8mb4_unicode_ci"}
    def __init__(self):
        """Подключение к БД"""
        self.connection = mariadb.connect(**self.INFO_DB)
        self.cursor = self.connection.cursor()
        self.logger = logging.getLogger(__name__)

    def db_disconnect(self):
        """Отключение от БД"""
        self.cursor.close()
        self.connection.close()
        self.logger.info(f'Data base disconnected')

    def check_ip_in_system(self, api_ip):
        """Проверка наличия ip в системе"""
        self.logger.info(f'Checking ip = %s in system' % api_ip)
        with allure.step(f'Checking ip = %s in system' % api_ip):
            try:
                self.cursor.execute(DataBaseRequests.CHECKING_IP_BY_SELECT)
                if not self.cursor.fetchone():
                    self.logger.info(f'IP = %s absent. Insert IP' % api_ip)
                    self.cursor.execute(f"{DataBaseRequests.INSERT_IP}'{api_ip}')")
                    self.connection.commit()
                else:
                    self.logger.debug(f'IP in system')
            except Exception as e:
                self.logger.error(f'Error processing request: {e}', exc_info=True)

    def delete_customer_by_email(self, customer: str):
        """Удаление пользователя по email"""
        self.logger.info(f'Deleting customer by email: %s' % customer)
        with allure.step(f'Deleting customer by email: %s' % customer):
            try:
                self.cursor.execute(f"{DataBaseRequests.DELETE_CUSTOMER_BY_EMAIL}'{customer}'")
                self.connection.commit()
                self.logger.debug(f'Customer with email = %s deleted' % customer)
            except Exception as e:
                self.logger.error(f'Error processing request: {e}', exc_info=True)

    def get_api_token(self):
        """Получение  api_token"""
        self.logger.info(f'Getting api token')
        with allure.step(f'Getting api token'):
            try:
                self.cursor.execute(DataBaseRequests.GET_API_KEY)
                result = self.cursor.fetchone()
                self.logger.debug(f'Api token = %s' % result)
                with allure.step(f'Api token = %s' % result):
                    return result
            except Exception as e:
                self.logger.error(f'Error processing request: {e}', exc_info=True)

    def get_products_with_value(self, value):
        """Получение списка продуктов с количеством равным, указанному количеству"""
        self.logger.info(f'Getting products with value = %s' % value)
        with allure.step(f'Getting products with value = %s' % value):
            try:
                self.cursor.execute(f"{DataBaseRequests.PRODUCTS_WITH_VALUE}'{value}'")
                result = self.cursor.fetchall()
                self.logger.debug(f'{len(result)} Products got')
                return result
            except Exception as e:
                self.logger.error(f'Error processing request: {e}', exc_info=True)

    def get_products_with_value_more_than_value(self, value):
        """Получение списка продуктов с количеством больше, указанного количества"""
        self.logger.info(f'Getting products with value > %s' % value)
        with allure.step(f'Getting products with value > %s' % value):
            try:
                self.cursor.execute(f"{DataBaseRequests.PRODUCTS_VALUE_MORE_THAN}'{value}'")
                result = self.cursor.fetchall()
                self.logger.debug(f'{len(result)} Products got')
                return result
            except Exception as e:
                self.logger.error(f'Error processing request: {e}', exc_info=True)

    def set_product_value(self, product_model, value):
        """Изменение количества товара"""
        self.logger.info(f'Setting product value = %s' % value)
        with allure.step(f'Setting product value = %s' % value):
            try:
                self.cursor.execute(f"{DataBaseRequests.SET_PRODUCT_VALUE_1}'{value}'{DataBaseRequests.SET_PRODUCT_VALUE_2}'{product_model}'")
                self.connection.commit()
                self.logger.debug(f'Product value={value} was set')
            except Exception as e:
                self.logger.error(f'Error processing request: {e}', exc_info=True)