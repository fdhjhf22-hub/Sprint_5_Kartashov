import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators import AuthLocators
from generators import generate_email, generate_password, generate_name
from urls import BASE_URL
import time
import os

# ---------- Функция закрытия модального окна ----------
def close_modal(driver, timeout=5):
    """Закрывает оверлей (модальное окно), если оно появилось."""
    try:
        overlay = WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "Modal_modal_overlay__x2ZCr"))
        )
        driver.execute_script("arguments[0].click();", overlay)
        return True
    except:
        return False

# ---------- Определение пути к Firefox ----------
def get_firefox_path():
    possible_paths = [
        r"C:\Program Files\Mozilla Firefox\firefox.exe",
        r"C:\Program Files (x86)\Mozilla Firefox\firefox.exe"
    ]
    for path in possible_paths:
        if os.path.exists(path):
            return path
    raise Exception("Firefox не найден. Установите Firefox или укажите путь вручную в options.binary_location")

# ---------- Фикстуры ----------
@pytest.fixture(scope="function")
def driver():
    service = Service("./geckodriver.exe")
    options = Options()
    options.binary_location = get_firefox_path()
    driver = webdriver.Firefox(service=service, options=options)
    driver.maximize_window()
    driver.get(BASE_URL)
    driver.refresh()
    time.sleep(1)
    yield driver
    driver.quit()

@pytest.fixture
def registered_user(driver):
    wait = WebDriverWait(driver, 15)
    driver.refresh()
    time.sleep(1)
    wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON)).click()
    wait.until(EC.element_to_be_clickable(AuthLocators.REGISTER_LINK)).click()
    wait.until(EC.visibility_of_element_located(AuthLocators.NAME_INPUT))
    name = generate_name()
    email = generate_email()
    password = generate_password()
    driver.find_element(*AuthLocators.NAME_INPUT).send_keys(name)
    driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(password)
    wait.until(EC.element_to_be_clickable(AuthLocators.REGISTER_BUTTON)).click()
    time.sleep(2)
    driver.get(BASE_URL)
    driver.refresh()
    return {"email": email, "password": password}