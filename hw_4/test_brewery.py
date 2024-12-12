import pytest
import requests
import cerberus


get_brewery = 'https://api.openbrewerydb.org/v1/breweries/'
get_random_breweries = 'https://api.openbrewerydb.org/v1/breweries/random'
get_breweries_by_city = 'https://api.openbrewerydb.org/v1/breweries?by_city='
get_breweries_by_type = 'https://api.openbrewerydb.org/v1/breweries?by_type='


def test_get_random_breweries(base_url, base_status_code):
    response = requests.get(get_random_breweries)
    assert response.status_code == base_status_code
    schema = {
        "id": {"type": "string"},
        "name": {"type": "string"},
        "brewery_type": {"type": "string"},
        "address_1": {"type": "string", 'nullable': True},
        "address_2": {"type": "string", 'nullable': True},
        "address_3": {"type": "string",  'nullable': True},
        "city": {"type": "string"},
        "state_province": {"type": "string"},
        "postal_code": {"type": "string"},
        "country": {"type": "string"},
        "longitude": {"type": "string", 'nullable': True},
        "latitude": {"type": "string", 'nullable': True},
        "phone": {"type": "string", 'nullable': True},
        "website_url": {"type": "string", 'nullable': True},
        "state": {"type": "string"},
        "street": {"type": "string", 'nullable': True}
    }

    v = cerberus.Validator()
    assert v.validate(response.json()[0], schema)


@pytest.mark.parametrize('city, city_1',
                         [('san_diego', 'San Diego'),
                          ('mount_pleasant', 'Mount Pleasant'),
                          ('austin', 'Austin')])
def test_get_breweries_by_city(base_url, base_status_code, city, city_1):
    tmp_url = get_breweries_by_city + city
    response = requests.get(tmp_url)
    res_json = response.json()[0]
    assert response.status_code == base_status_code
    assert res_json['city'] == city_1


@pytest.mark.parametrize('brewery_type', ['micro', 'nano', 'regional', 'brewpub'
    , 'large', 'planning', 'contract', 'bar', 'proprietor', 'closed'])
def test_get_breweries_by_type(base_url, base_status_code, brewery_type):
    tmp_url = get_breweries_by_type + brewery_type
    response = requests.get(tmp_url)
    res_json = response.json()[0]
    assert response.status_code == base_status_code
    assert res_json['brewery_type'] == brewery_type


@pytest.mark.parametrize('size_list', [49, 50 , 51])
def test_max_number_of_breweries(base_url, base_status_code, size_list):
    tmp_url = get_random_breweries + '?size=' + str(size_list)
    response = requests.get(tmp_url)
    res_json = response.json()
    assert response.status_code == base_status_code
    if size_list <= 50:
        assert len(res_json) == size_list
    else:
        assert len(res_json) == 50


def test_for_check_get_by_id(base_url, base_status_code):
    response = requests.get(get_random_breweries)
    assert response.status_code == base_status_code

    res_json = response.json()
    brewery_id = res_json[0].get("id")
    response = requests.get(get_brewery + brewery_id)
    res_json = response.json()
    assert response.status_code == base_status_code
    assert brewery_id == res_json.get("id")
