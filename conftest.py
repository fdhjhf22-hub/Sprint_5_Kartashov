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
import os

def remove_overlay(driver):
    try:
        driver.execute_script("""
            var overlay = document.querySelector('.Modal_modal_overlay__x2ZCr');
            if (overlay) overlay.remove();
            var closeBtn = document.querySelector('button.Modal_modal__close');
            if (closeBtn) closeBtn.remove();
        """)
    except:
        pass

def js_click(driver, element):
    driver.execute_script("arguments[0].click();", element)

@pytest.fixture(scope="function")
def driver():
    # Используем webdriver-manager для автоматического управления драйвером
    try:
        from webdriver_manager.firefox import GeckoDriverManager
        service = Service(GeckoDriverManager().install())
    except ImportError:
        # fallback: предполагаем, что geckodriver.exe лежит в корне проекта
        service = Service("./geckodriver.exe")
    options = Options()
    # Не указываем binary_location – Selenium сам найдёт Firefox в системе
    driver = webdriver.Firefox(service=service, options=options)
    driver.maximize_window()
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(AuthLocators.LOGIN_BUTTON_MAIN))
    remove_overlay(driver)
    yield driver
    driver.quit()

@pytest.fixture
def registered_user(driver):
    wait = WebDriverWait(driver, 60)
    remove_overlay(driver)
    personal_btn = wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON))
    js_click(driver, personal_btn)
    register_link = wait.until(EC.element_to_be_clickable(AuthLocators.REGISTER_LINK))
    js_click(driver, register_link)
    wait.until(EC.visibility_of_element_located(AuthLocators.NAME_INPUT))
    name = generate_name()
    email = generate_email()
    password = generate_password()
    driver.find_element(*AuthLocators.NAME_INPUT).send_keys(name)
    driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(password)
    reg_btn = wait.until(EC.element_to_be_clickable(AuthLocators.REGISTER_BUTTON))
    js_click(driver, reg_btn)
    remove_overlay(driver)
    wait.until(EC.visibility_of_element_located(AuthLocators.LOGIN_BUTTON))
    driver.get(BASE_URL)
    wait.until(EC.visibility_of_element_located(AuthLocators.LOGIN_BUTTON_MAIN))
    return {"email": email, "password": password}