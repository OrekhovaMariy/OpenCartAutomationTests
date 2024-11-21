import json
from hw_3.files import USERS


def user_reader(reference: dict) -> list[dict]:
    list_of_ref = reference["users"]
    list_of_users = []

    with open(USERS, "r") as u:
        users = json.load(u)

    for user in users:
        user_dict = {}
        for key in user:
            if key in list_of_ref:
                user_dict[key] = user[key]
            else:
                pass
        list_of_users.append(user_dict)

    return list_of_users
