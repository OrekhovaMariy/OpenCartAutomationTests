import requests
import urllib.parse
from requests import Response

from diplomnaya_open_cart_project.tests.conftest import BASE_URL
from diplomnaya_open_cart_project.tests_data.tests_data import AdminPageData


def get_id_session():
    crm_url = BASE_URL + "/index.php?route=api/login"
    s = requests.Session()

    user_name = AdminPageData.LOGIN
    key = 'L3MYyzlYMRL8gBcpCm6CdrVarFUXtPORZkJKP7vgaY8M8EIZWOr3EJxq'
    # Actually, key is 256 character-long

    s.post(crm_url, data={'username': user_name, 'key': key}).text

    str_of_data = '{"user_auth":{ "user_name":"RestUser","password" : "941589cd8fb0bd94d9148388bd838efa"}}'
    payload = {"method": "login",
               "input_type": "JSON",
               "response_type": "JSON",
               "rest_data":str_of_data}
    data = urllib.parse.urlencode(payload)
    print(data)
    # data = 'method=login&input_type=JSON&response_type=JSON&rest_data=%7B%22user_auth%22%3A%7B%22user_name%22%3A%22RestUser%22%2C%20%22password%22%3A%22941589cd8fb0bd94d9148388bd838efa%22%7D%7D'
    headers = {
        'Content-Type': 'application/x-www-form-urlencoded',
    }

    response = requests.request("POST", CRM_URL, headers=headers, params=data)

    print(response.text)