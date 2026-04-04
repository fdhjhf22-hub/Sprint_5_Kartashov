from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators import AuthLocators
from generators import generate_name, generate_email, generate_password
from conftest import remove_overlay, js_click

class TestRegistration:
    def test_successful_registration(self, driver):
        remove_overlay(driver)
        wait = WebDriverWait(driver, 60)
        personal_btn = wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON))
        js_click(driver, personal_btn)
        register_link = wait.until(EC.element_to_be_clickable(AuthLocators.REGISTER_LINK))
        js_click(driver, register_link)
        driver.find_element(*AuthLocators.NAME_INPUT).send_keys(generate_name())
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(generate_password())
        reg_btn = wait.until(EC.element_to_be_clickable(AuthLocators.REGISTER_BUTTON))
        js_click(driver, reg_btn)
        remove_overlay(driver)
        assert wait.until(EC.visibility_of_element_located(AuthLocators.LOGIN_BUTTON))

    def test_password_error(self, driver):
        remove_overlay(driver)
        wait = WebDriverWait(driver, 90)
        personal_btn = wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON))
        js_click(driver, personal_btn)
        register_link = wait.until(EC.element_to_be_clickable(AuthLocators.REGISTER_LINK))
        js_click(driver, register_link)
        driver.find_element(*AuthLocators.NAME_INPUT).send_keys(generate_name())
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(generate_email())
        password_input = driver.find_element(*AuthLocators.PASSWORD_INPUT)
        password_input.send_keys("123")
        # Потеря фокуса с поля пароля (вызывает проверку)
        password_input.click()
        driver.find_element(*AuthLocators.NAME_INPUT).click()
        # Ожидание сообщения об ошибке (с запасным локатором)
        try:
            error = wait.until(EC.visibility_of_element_located(AuthLocators.PASSWORD_ERROR))
        except:
            error = wait.until(EC.visibility_of_element_located((By.XPATH, "//p[contains(text(), 'Некорректный')]")))
        assert error.is_displayed()