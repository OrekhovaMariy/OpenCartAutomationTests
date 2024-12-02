import json
from hw_3.files import USERS


def user_reader() -> list[dict]:
    list_of_users = []

    with open(USERS, "r") as u:
        users = json.load(u)

    for user in users:
        list_of_users.append({
        "name": user["name"],
        "gender": user["gender"],
        "address": user["address"],
        "age": user["age"],
        "books": []
        })

    return list_of_users
