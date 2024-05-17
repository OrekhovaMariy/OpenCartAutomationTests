import os

print(os.getenv("CI_USER"))
print(os.getenv("CI_PASSWORD", "default_password"))
