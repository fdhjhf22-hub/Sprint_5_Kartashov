from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import AuthLocators
from generators import generate_name, generate_email, generate_password
from conftest import close_modal
import time

class TestRegistration:
    def test_successful_registration(self, driver):
        wait = WebDriverWait(driver, 15)
        wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthLocators.REGISTER_LINK)).click()
        driver.find_element(*AuthLocators.NAME_INPUT).send_keys(generate_name())
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(generate_password())
        wait.until(EC.element_to_be_clickable(AuthLocators.REGISTER_BUTTON)).click()
        
        # Закрываем возможное модальное окно
        close_modal(driver)
        time.sleep(1)
        
        # Ожидаем появления кнопки "Войти" на странице входа
        wait.until(EC.visibility_of_element_located(AuthLocators.LOGIN_BUTTON))
        assert driver.find_element(*AuthLocators.LOGIN_BUTTON).is_displayed()

    def test_password_error(self, driver):
        wait = WebDriverWait(driver, 15)
        wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthLocators.REGISTER_LINK)).click()
        driver.find_element(*AuthLocators.NAME_INPUT).send_keys(generate_name())
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys("123")
        wait.until(EC.element_to_be_clickable(AuthLocators.REGISTER_BUTTON)).click()
        error = wait.until(EC.visibility_of_element_located(AuthLocators.PASSWORD_ERROR))
        assert error.is_displayed()