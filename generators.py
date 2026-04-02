import random
import string

def generate_email():
    first_name = "test"
    last_name = "testov"
    cohort = "5"  # замените на номер вашей когорты (цифру)
    random_digits = ''.join(random.choices(string.digits, k=3))
    return f"{first_name}_{last_name}_{cohort}_{random_digits}@yandex.ru"

def generate_password():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

def generate_name():
    return "User_" + ''.join(random.choices(string.ascii_letters, k=5))