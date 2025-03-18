import requests
import urllib.parse
from requests import Response

from diplomnaya_open_cart_project.test_data.tests_data import ID_SESSION_URL
from diplomnaya_open_cart_project.test_data.tests_data import AdministrationPageData


def get_id_session():
    payload = {'username': 'Default',
               'key': 'cf2084942495b3b2ddb2a5c7e1d56521a42503e2712e51aaa4ef9f441503eb9e4de1eb89bf66a1bd775acb9da2a44'
                      'd0a7a9488aabc4784010d7e14e6a9d8d74ac86b200c9456aca320ecc56d4dbf0e8b5cbd606d0c6c59483d85612869'
                      'c190779eb3ebde5ac220da5befed8c877f0533809752edad3cab3ce62d9bab076836f2'}

    response = requests.request("POST", ID_SESSION_URL, data=payload)

    print(response.json())

get_id_session()