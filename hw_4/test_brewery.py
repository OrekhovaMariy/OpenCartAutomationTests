import pytest
import requests
import cerberus

from hw_4.schemes import schema_brewery


brewery_base_url = 'https://api.openbrewerydb.org/v1/breweries/'


def test_get_random_breweries(base_url, base_status_code):
    tmp_url = brewery_base_url + "/random"
    response = requests.get(tmp_url)
    assert response.status_code == base_status_code
    v = cerberus.Validator()
    assert v.validate(response.json()[0], schema_brewery)


@pytest.mark.parametrize('city, city_1',
                         [('san_diego', 'San Diego'),
                          ('mount_pleasant', 'Mount Pleasant'),
                          ('austin', 'Austin')])
def test_get_breweries_by_city(base_url, base_status_code, city, city_1):
    tmp_url = brewery_base_url + "?by_city=" + city
    response = requests.get(tmp_url)
    res_json = response.json()[0]
    assert response.status_code == base_status_code
    assert res_json['city'] == city_1


@pytest.mark.parametrize('brewery_type', ['micro', 'nano', 'regional', 'brewpub'
    , 'large', 'planning', 'contract', 'bar', 'proprietor', 'closed'])
def test_get_breweries_by_type(base_url, base_status_code, brewery_type):
    tmp_url = brewery_base_url + "?by_type=" + brewery_type
    response = requests.get(tmp_url)
    res_json = response.json()[0]
    assert response.status_code == base_status_code
    assert res_json['brewery_type'] == brewery_type


@pytest.mark.parametrize('size_list', [49, 50 , 51])
def test_max_number_of_breweries(base_url, base_status_code, size_list):
    tmp_url = brewery_base_url + "/random" + '?size=' + str(size_list)
    response = requests.get(tmp_url)
    res_json = response.json()
    assert response.status_code == base_status_code
    if size_list <= 50:
        assert len(res_json) == size_list
    else:
        assert len(res_json) == 50


def test_for_check_get_by_id(base_url, base_status_code):
    tmp_url = brewery_base_url + "/random"
    response_1 = requests.get(tmp_url)
    assert response_1.status_code == base_status_code

    res_json = response_1.json()
    brewery_id = res_json[0].get("id")
    response_2 = requests.get(brewery_base_url + brewery_id)
    res_json = response_2.json()
    assert response_2.status_code == base_status_code
    assert brewery_id == res_json.get("id")
