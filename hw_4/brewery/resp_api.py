import requests
from requests import Response


BREWERY_URL = 'https://api.openbrewerydb.org/v1/breweries'

def get_rend_brewery() -> Response:
    return requests.get(f'{BREWERY_URL}/random')


def get_breweries_by_city(city) -> Response:
    return requests.get(f'{BREWERY_URL}?by_city={city}')


def get_breweries_by_type(brewery_type) -> Response:
    return requests.get(f'{BREWERY_URL}?by_type={brewery_type}')


def max_number_of_breweries(size_list) -> Response:
    return requests.get(f'{BREWERY_URL}/random?size={size_list}')


def get_brewery_by_id(brewery_id) -> Response:
    return requests.get(f'{BREWERY_URL}/{brewery_id}')
