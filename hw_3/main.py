import json
from hw_3.books_reader import books_reader
from hw_3.user_reader import user_reader


users_books = user_reader()
books_gen = books_reader()

while True:
    try:
        for user in users_books:
            user["books"].append(next(books_gen))
    except StopIteration:
        break


with open("result.json", "w") as f:
    s = json.dumps(users_books, indent=4)
    f.write(s)
