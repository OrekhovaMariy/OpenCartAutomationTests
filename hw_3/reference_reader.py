import json
from hw_3.files import REFERENCE


def reference_reader() -> dict:
    dict_of_reference = {}

    with open(REFERENCE, "r") as refer:
        ref_lists = json.load(refer)

    book_list = []
    user_list = []
    for ref in ref_lists:
        for key in ref:
            if key == "books":
                for book in ref["books"]:
                    for key_in_book in book:
                        book_list.append(key_in_book)
            else:
                user_list.append(key)

    dict_of_reference["users"] = user_list
    dict_of_reference["books"] = book_list
    return dict_of_reference
