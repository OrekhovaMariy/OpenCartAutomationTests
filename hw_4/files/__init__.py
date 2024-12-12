import os.path

FILES_DIR = os.path.dirname(__file__)

def get_path(filename: str):
    return os.path.join(FILES_DIR, filename)

DOGS = get_path(filename="dogs.json")
USERS = get_path(filename="user.json")