import pytest

from hw_4.dogs.produce_data import dogs_reader, dogs_breeds_generator
from hw_4.dogs.resp_api import (get_list_all_breeds, get_random_dog_image, get_image_by_breed,
                                get_all_sub_breeds, get_random_bread_image)


def test_list_all_breeds(base_url, base_status_code):
    response = get_list_all_breeds()
    assert response.status_code == base_status_code
    assert response.json() == dogs_reader()
    assert response.json().get("status") == "success"


def test_random_dog_image(base_url, base_status_code):
    response = get_random_dog_image()
    assert response.status_code == base_status_code
    assert response.json().get("status") == "success"


@pytest.mark.parametrize('breed', ['hound', 'frise'])
@pytest.mark.parametrize('count_of_images',
                         ['/images', '/images/random', '/images/random/3'])
def test_image_by_breed(base_url, base_status_code, breed, count_of_images):
    response = get_image_by_breed(breed, count_of_images)
    assert response.status_code == base_status_code
    assert response.json().get("status") == "success"


@pytest.mark.parametrize('breed', ['hound', 'mastiff', 'mix'])
def test_all_sub_breeds(base_url, base_status_code, breed):
    response = get_all_sub_breeds(breed)
    assert response.status_code == base_status_code
    assert response.json().get("message") == dogs_reader().get("message").get(breed)
    assert response.json().get("status") == "success"


def test_check_random_bread_image(base_url, base_status_code):
    dogs_gen = dogs_breeds_generator()

    while True:
        try:
            breed = next(dogs_gen)
            response = get_random_bread_image(breed)
            assert response.status_code == base_status_code
            assert response.json().get("message")
            assert response.json().get("status") == "success"
        except StopIteration:
            break
