import pytest
import cerberus

from hw_4.brewery.resp_api import (get_rend_brewery, get_breweries_by_city, get_breweries_by_type,
                                   max_number_of_breweries, get_brewery_by_id)
from hw_4.brewery.schema import schema_brewery


def test_get_random_breweries(base_url, base_status_code):
    response = get_rend_brewery()
    assert response.status_code == base_status_code
    v = cerberus.Validator()
    assert v.validate(response.json()[0], schema_brewery)


@pytest.mark.parametrize('city, city_1',
                         [('san_diego', 'San Diego'),
                          ('mount_pleasant', 'Mount Pleasant'),
                          ('austin', 'Austin')])
def test_get_breweries_by_city(base_url, base_status_code, city, city_1):
    response = get_breweries_by_city(city)
    res_json = response.json()[0]
    assert response.status_code == base_status_code
    assert res_json['city'] == city_1


@pytest.mark.parametrize('brewery_type', ['micro', 'nano', 'regional', 'brewpub'
    , 'large', 'planning', 'contract', 'bar', 'proprietor', 'closed'])
def test_get_breweries_by_type(base_url, base_status_code, brewery_type):
    response = get_breweries_by_type(brewery_type)
    res_json = response.json()[0]
    assert response.status_code == base_status_code
    assert res_json['brewery_type'] == brewery_type


@pytest.mark.parametrize('size_list', [49, 50 , 51])
def test_max_number_of_breweries(base_url, base_status_code, size_list):
    response = max_number_of_breweries(size_list)
    res_json = response.json()
    assert response.status_code == base_status_code
    if size_list <= 50:
        assert len(res_json) == size_list
    else:
        assert len(res_json) == 50


def test_for_check_get_by_id(base_url, base_status_code):
    response_1 = get_rend_brewery()
    assert response_1.status_code == base_status_code

    res_json = response_1.json()
    brewery_id = res_json[0].get("id")
    response_2 = get_brewery_by_id(brewery_id)
    res_json = response_2.json()
    assert response_2.status_code == base_status_code
    assert brewery_id == res_json.get("id")
