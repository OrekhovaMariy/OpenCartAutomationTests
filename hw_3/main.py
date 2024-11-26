import json
from hw_3.books_reader import books_reader
from hw_3.user_reader import user_reader


users_books = user_reader()

num = 0
i = 0
for book in books_reader():
    if num >= len(users_books):
        i = num % len(users_books)
        users_books[i]["books"].append(book)
    else:
        i = num
        users_books[i]["books"].append(book)
    num += 1

with open("result.json", "w") as f:
    s = json.dumps(users_books, indent=4)
    f.write(s)
