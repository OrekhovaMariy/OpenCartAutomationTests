import random
import psycopg2
from data_base_requests.data_for_requests import (INFO_DB, SELECT_REGION_CODE, SELECT_USER_BY_UPN,
                                                  SELECT_BUSENESS_ROLE_USER_ID, SELECT_BUSENESS_ROLE_ID_BY_NAME,
                                                  ADD_PASSWORD_TO_USER, SELECT_MAX_ID_FROM_TABLE, CHECK_STATUS_OF_REQUEST)


# Подключение к БД
def db_connect():
    conn = psycopg2.connect(**INFO_DB)
    cursor = conn.cursor()
    return cursor, conn


# Отключение от БД
def db_disconnect(cursor, conn):
    cursor.close()
    conn.close()


# Запрос для проверки, что добавляемая роль у пользователя есть
def check_added_role(user: str, added_role: str) -> bool:
    db = db_connect()
    db[0].execute(f"{SELECT_BUSENESS_ROLE_ID_BY_NAME}'{added_role}'")
    added_role_name = db[0].fetchone()
    db[0].execute(f"{SELECT_USER_BY_UPN}'{user}'")
    user_id = db[0].fetchone()
    db[0].execute(f"{SELECT_BUSENESS_ROLE_USER_ID}{user_id[0]}")
    user_roles_id = db[0].fetchall()
    for role_id in user_roles_id:
        if role_id[0] == added_role_name[0]:
            # print(f"'{check_added_role.__name__}' {role_id[0]} == {added_role_name[0]}")
            db_disconnect(*db)
            return True
    db_disconnect(*db)
    return False


# Запрос для проверки строкового значения определенного атрибута
def check_atr_value(table: str, atr: str, atr_for_search: str, value_atr_for_search: str, value: str) -> bool:
    db = db_connect()
    db[0].execute(f"SELECT {atr} FROM {table} WHERE {atr_for_search} = '{value_atr_for_search}'")
    found_value = db[0].fetchone()
    print(f"'{check_atr_value.__name__}' found_value == value: {found_value[0] == value}" )
    db_disconnect(*db)
    return found_value[0] == value


# Запрос для выбора рандомного кода региона, который используется в адресе организации
def select_region_code() -> str:
    db = db_connect()
    db[0].execute(SELECT_REGION_CODE)
    codes_region = db[0].fetchall()
    random_reg_id = random.randrange(0, len(codes_region) - 1)
    random_reg = codes_region[random_reg_id][0]
    db_disconnect(*db)
    return random_reg


# Запрос для добавления роли пользователю
def add_to_user_some_role(role: str, user: str) -> bool:
    db = db_connect()
    db[0].execute(f"SELECT grantrole('{role}', '{user}', null)")
    db[1].commit()
    db_disconnect(*db)
    res = check_added_role(user, role)
    print(f"'{add_to_user_some_role.__name__}' result = {res}")
    return res


# Запрос на добавление пароля пользователю
def add_password_to_user(user: str) -> bool:
    db = db_connect()
    db[0].execute(f"{ADD_PASSWORD_TO_USER}'{user}'")
    db[1].commit()
    res = check_atr_value("c_user", "password","upn", user,
                           "$2a$12$dWTU6wzU8JXC/xk9.HU.GummKLev3d6FPZjAi7AsbLzbpM1U7bora")
    db_disconnect(*db)
    return res


# Запрос на поиск последнего запроса на подключение к системе Госключ
def last_request(table_name: str) -> int:
    db = db_connect()
    db[0].execute(f"{SELECT_MAX_ID_FROM_TABLE}{table_name}")
    res = db[0].fetchone()
    db_disconnect(*db)
    return res[0]


# Запрос для проверки статуса запроса
def check_status_of_request(table_name: str, request_id: int) -> str:
    db = db_connect()
    db[0].execute(f"{CHECK_STATUS_OF_REQUEST}{table_name} WHERE id = {request_id}")
    res = db[0].fetchone()
    db_disconnect(*db)
    return res[0]

# add_to_user_some_role('Куратор от организации', "TestUser806982374@gk.rosatom.local")
# check_added_role('TestUser523681331@gk.rosatom.local', 'Уполномоченное лицо от организации')
# add_password_to_user("TestUser744693824@gk.rosatom.local")
# check_atr_value("c_user", "password","upn", "TestUser523681331@gk.rosatom.local",
#                            "$2a$12$dWTU6wzU8JXC/xk9.HU.GummKLev3d6FPZjAi7AsbLzbpM1U7bora")
print(last_request("bpm_gos_key_request"))