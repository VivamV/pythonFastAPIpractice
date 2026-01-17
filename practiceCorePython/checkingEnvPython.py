#do pip install python-dotenv
from dotenv import load_dotenv

import os

load_dotenv()   # reads .env

name = os.getenv("NAME")
age = os.getenv("AGE")

print(name, age)