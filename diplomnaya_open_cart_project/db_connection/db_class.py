import mysql.connector as mariadb
from mysql.connector import Error

from diplomnaya_open_cart_project.test_data.tests_data import SELECT_CUSTOMER_BY_EMAIL


class DBConnection:
    INFO_DB = {"database": "bitnami_opencart", "user": "bn_opencart",
                "host": "localhost", "port": "3306", "collation": "utf8mb4_unicode_ci"}
    def __init__(self):
        """Подключение к БД"""
        self.connection = mariadb.connect(**self.INFO_DB)
        self.cursor = self.connection.cursor()
        print("connection establish")

    def db_disconnect(self):
        """Отключение от БД"""
        self.cursor.close()
        self.connection.close()

    def select_customer_by_email(self, user: str):
        """Поиск пользователя по email"""
        self.cursor.execute(f"{SELECT_CUSTOMER_BY_EMAIL}'{user}'")
        print(self.cursor.fetchone())
        self.connection.commit()
        self.db_disconnect()

db = DBConnection()
db.select_customer_by_email("oreh@mail.ru")