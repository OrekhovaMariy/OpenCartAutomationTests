import pytest
import requests

from hw_4.pretests_data import dogs_reader, dogs_breeds_generator


breed_base_url = 'https://dog.ceo/api/breed'


def test_list_all_breeds(base_url, base_status_code):
    tmp_url = breed_base_url + "s/list/all"
    response = requests.get(tmp_url)
    assert response.status_code == base_status_code
    assert response.json() == dogs_reader()
    assert response.json().get("status") == "success"


def test_random_dog_image(base_url, base_status_code):
    tmp_url = breed_base_url + "s/image/random"
    response = requests.get(tmp_url)
    assert response.status_code == base_status_code
    assert response.json().get("status") == "success"


@pytest.mark.parametrize('breed', ['hound', 'frise'])
@pytest.mark.parametrize('count_of_images',
                         ['/images', '/images/random', '/images/random/3'])
def test_image_by_breed(base_url, base_status_code, breed, count_of_images):
    tmp_url = breed_base_url + "/" + breed + count_of_images
    response = requests.get(tmp_url)
    assert response.status_code == base_status_code
    assert response.json().get("status") == "success"


@pytest.mark.parametrize('breed', ['hound', 'mastiff', 'mix'])
def test_all_sub_breeds(base_url, base_status_code, breed):
    tmp_url = breed_base_url + "/" + breed + '/list'
    response = requests.get(tmp_url)
    assert response.status_code == base_status_code
    assert response.json().get("message") == dogs_reader().get("message").get(breed)
    assert response.json().get("status") == "success"


def test_check_random_bread_image(base_url, base_status_code):
    dogs_gen = dogs_breeds_generator()

    while True:
        try:
            breed = next(dogs_gen)
            tmp_url = breed_base_url + "/" + breed + '/images/random'
            response = requests.get(tmp_url)
            assert response.status_code == base_status_code
            assert response.json().get("message")
            assert response.json().get("status") == "success"
        except StopIteration:
            break
