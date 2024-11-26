from csv import DictReader
from hw_3.files import BOOKS


def books_reader():
    with open(BOOKS, newline='') as books:
        data_books = list(DictReader(books))

        for row in data_books:
            yield {
                "title": row["Title"],
                "author": row["Author"],
                "pages": row["Pages"],
                "genre": row["Genre"]
            }
