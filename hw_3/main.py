import json
from hw_3.books_reader import book_reader
from hw_3.reference_reader import reference_reader
from hw_3.user_reader import user_reader


reference = reference_reader()
list_of_book = book_reader(reference)
list_of_user = user_reader(reference)

result = []
user_books = []

num = 0
for i in range(len(list_of_book)):
    if i >= len(list_of_user):
        num = i % len(list_of_user)
        user_books[num].append(list_of_book[i])
    else:
        tmp_list = [list_of_book[i]]
        user_books.append(tmp_list)

for i in range(len(list_of_user)):
    tmp_dict = list_of_user[i]
    if i >= len(user_books):
        tmp_dict["books"] = []
    else:
        tmp_dict["books"] = user_books[i]
    result.append(tmp_dict)

with open("result.json", "w") as f:
    s = json.dumps(result, indent=4)
    f.write(s)
