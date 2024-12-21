import requests
from requests import Response


DATA_URL = 'https://jsonplaceholder.typicode.com/posts'


def get_get_data() -> Response:
    return  requests.get(DATA_URL)


def put_update_data(id_note, headers, json_data) -> Response:
    return requests.put(f'{DATA_URL}/{id_note}', headers=headers, data=json_data)


def post_data(headers, json_data) -> Response:
    return requests.post(DATA_URL, headers=headers, data=json_data)


def patch_data(id_note, headers, json_data) -> Response:
    return requests.patch(f'{DATA_URL}/{id_note}', headers=headers, data=json_data)


def delete_data(random_post_number) -> Response:
    return requests.delete(f'{DATA_URL}/{random_post_number}')
