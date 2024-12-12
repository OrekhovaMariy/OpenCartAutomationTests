import cerberus
import json
import random
import requests
import pytest


dating_url = 'https://jsonplaceholder.typicode.com/posts'


def test_get_data(base_url, base_status_code):
    response = requests.get(dating_url)
    assert response.status_code == base_status_code
    schema = {
        "id": {"type": "number"},
        "title": {"type": "string"},
        "body": {"type": "string"},
        "userId": {"type": "number"}
    }
    v = cerberus.Validator()
    assert v.validate(response.json()[0], schema)


@pytest.mark.parametrize('id_note, title, body, user_id', [(1, 'foo', 'bar', 1)])
def test_update(base_url, base_status_code, id_note, title, body, user_id):
    headers = {'Content-type': 'application/json; charset=UTF-8'}
    json_data = json.dumps({'id': id_note,
                            'title': title,
                            'body': body,
                            'userId': user_id,
                            })
    tmp_url = dating_url + '/' + str(id_note)
    response = requests.request("PUT", tmp_url, headers=headers, data=json_data)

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

    response = requests.request("POST", dating_url, headers=headers, data=json_data)

    assert response.status_code == 201
    assert response.json().get("title") == title
    assert response.json().get("body") == body
    assert response.json().get("userId") == user_id


@pytest.mark.parametrize('id_note, title', [(1, 'boo')])
def test_patch(base_url, base_status_code, id_note, title):
    headers = {'Content-type': 'application/json; charset=UTF-8'}
    json_data = json.dumps({'title': title})
    tmp_url = dating_url + '/' + str(id_note)
    response = requests.request("PATCH", tmp_url, headers=headers, data=json_data)

    assert response.status_code == base_status_code
    assert response.json().get("id") == id_note
    assert response.json().get("title") == title


def test_delete(base_url, base_status_code):
    random_post_number = random.randint(1, 100)
    tmp_url = dating_url + '/' + str(random_post_number)
    response = requests.request("DELETE", tmp_url)

    assert response.status_code == base_status_code
    assert not response.json()
