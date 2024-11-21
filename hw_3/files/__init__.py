import os.path

FILES_DIR = os.path.dirname(__file__)

def get_path(filename: str):
    return os.path.join(FILES_DIR, filename)

BOOKS = get_path(filename="books.csv")
USERS = get_path(filename="user.json")
REFERENCE = get_path(filename="reference.json")