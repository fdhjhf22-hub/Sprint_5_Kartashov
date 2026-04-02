import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from locators import AuthLocators
from generators import generate_email, generate_password, generate_name

@pytest.fixture(params=["firefox"], scope="function")
def driver(request):
    browser_name = request.param
    if browser_name == "firefox":
        # geckodriver.exe лежит в корне проекта
        service = Service("./geckodriver.exe")
        options = webdriver.FirefoxOptions()
        driver = webdriver.Firefox(service=service, options=options)
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")
    driver.maximize_window()
    driver.get("https://stellarburgers.nomoreparties.site/")
    yield driver
    driver.quit()

@pytest.fixture
def registered_user(driver):
    driver.find_element(*AuthLocators.PERSONAL_ACCOUNT_BUTTON).click()
    driver.find_element(*AuthLocators.REGISTER_LINK).click()
    name = generate_name()
    email = generate_email()
    password = generate_password()
    driver.find_element(*AuthLocators.NAME_INPUT).send_keys(name)
    driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*AuthLocators.REGISTER_BUTTON).click()
    # После регистрации возвращаемся на главную
    driver.get("https://stellarburgers.nomoreparties.site/")
    return {"email": email, "password": password}