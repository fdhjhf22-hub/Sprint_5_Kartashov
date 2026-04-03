import random
import string

def generate_email():
    digits = ''.join(random.choices(string.digits, k=3))
    return f"test_testov_5_{digits}@yandex.ru"

def generate_password():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

def generate_name():
    return "User_" + ''.join(random.choices(string.ascii_letters, k=5))