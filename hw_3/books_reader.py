from csv import DictReader

from hw_3.files import BOOKS

list_of_book = []

def book_reader(reference: dict) -> list[dict]:
    list_of_ref = reference["books"]
    with open(BOOKS, newline='') as b:
        reader = DictReader(b)

        for row in reader:
            book = {}
            for key in row:
                if key.lower() in list_of_ref:
                    book[key.lower()] = row[key]
                else:
                    pass
            list_of_book.append(book)

    return list_of_book