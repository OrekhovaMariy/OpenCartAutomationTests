import json

from hw_4.files import DOGS


def dogs_reader()->dict:
    with open(DOGS, "r") as dogs:
        data = json.load(dogs)
    return data


def dogs_breeds_generator():
    breeds = dogs_reader().get("message")
    for key in breeds:
        yield key


