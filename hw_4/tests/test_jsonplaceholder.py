import cerberus
import json
import random
import requests
import pytest

from hw_4.jsonplaceholder.schema import schema_json_place_holder
from hw_4.jsonplaceholder.rest_api import (get_get_data, put_update_data, post_data,
                                           patch_data, delete_data)


def test_get_data(base_url, base_status_code):
    response = get_get_data()
    assert response.status_code == base_status_code
    v = cerberus.Validator()
    assert v.validate(response.json()[0], schema_json_place_holder)


@pytest.mark.parametrize('id_note, title, body, user_id', [(1, 'foo', 'bar', 1)])
def test_update(base_url, base_status_code, id_note, title, body, user_id):
    headers = {'Content-type': 'application/json; charset=UTF-8'}
    json_data = json.dumps({'id': id_note,
                            'title': title,
                            'body': body,
                            'userId': user_id,
                            })
    response = put_update_data(id_note, headers, json_data)
    assert response.status_code == base_status_code
    assert response.json().get("id") == id_note
    assert response.json().get("title") == title
    assert response.json().get("body") == body
    assert response.json().get("userId") == user_id


@pytest.mark.parametrize('title, body, user_id', [('foo', 'bar', 1)])
def test_create(base_url, base_status_code, title, body, user_id):
    headers = {'Content-type': 'application/json; charset=UTF-8'}
    json_data = json.dumps({'title': title,
                            'body': body,
                            'userId': user_id,
                            })
    response = post_data(headers, json_data)
    assert response.status_code == 201
    assert response.json().get("title") == title
    assert response.json().get("body") == body
    assert response.json().get("userId") == user_id


@pytest.mark.parametrize('id_note, title', [(1, 'boo')])
def test_patch(base_url, base_status_code, id_note, title):
    headers = {'Content-type': 'application/json; charset=UTF-8'}
    json_data = json.dumps({'title': title})
    response = patch_data(id_note, headers, json_data)
    assert response.status_code == base_status_code
    assert response.json().get("id") == id_note
    assert response.json().get("title") == title


def test_delete(base_url, base_status_code):
    random_post_number = random.randint(1, 100)
    response = delete_data(random_post_number)
    assert response.status_code == base_status_code
    assert not response.json()
