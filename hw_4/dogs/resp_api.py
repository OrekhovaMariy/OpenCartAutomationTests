import requests
from requests import Response


BREED_URL = 'https://dog.ceo/api/breed'


def get_list_all_breeds() -> Response:
    return requests.get(f'{BREED_URL}s/list/all')


def get_random_dog_image() -> Response:
    return requests.get(f'{BREED_URL}s/image/random')


def get_image_by_breed(breed, count_of_images) -> Response:
    return requests.get(f'{BREED_URL}/{breed}{count_of_images}')


def get_all_sub_breeds(breed) -> Response:
    return requests.get(f'{BREED_URL}/{breed}/list')


def get_random_bread_image(breed) -> Response:
    return requests.get(f'{BREED_URL}/{breed}/images/random')
