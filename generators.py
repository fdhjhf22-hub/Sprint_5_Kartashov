import random
import string
import time

def generate_email():
    timestamp = int(time.time() * 1000)
    return f"test_testov_5_{timestamp}@yandex.ru"

def generate_password():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

def generate_name():
    return "User_" + ''.join(random.choices(string.ascii_letters, k=5))