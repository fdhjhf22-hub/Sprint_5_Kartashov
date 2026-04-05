from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import AuthLocators, MainPageLocators
from conftest import remove_overlay, js_click

class TestLogin:
    def test_login_from_main_button(self, driver, registered_user):
        remove_overlay(driver)
        wait = WebDriverWait(driver, 60)
        login_main = wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON_MAIN))
        js_click(driver, login_main)
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        login_btn = wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON))
        js_click(driver, login_btn)
        remove_overlay(driver)
        assert wait.until(EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON))

    def test_login_from_personal_account_button(self, driver, registered_user):
        remove_overlay(driver)
        wait = WebDriverWait(driver, 60)
        personal_btn = wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON))
        js_click(driver, personal_btn)
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        login_btn = wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON))
        js_click(driver, login_btn)
        remove_overlay(driver)
        assert wait.until(EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON))

    def test_login_from_register_page(self, driver, registered_user):
        remove_overlay(driver)
        wait = WebDriverWait(driver, 60)
        personal_btn = wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON))
        js_click(driver, personal_btn)
        register_link = wait.until(EC.element_to_be_clickable(AuthLocators.REGISTER_LINK))
        js_click(driver, register_link)
        login_link = wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_LINK_ON_REGISTER_PAGE))
        js_click(driver, login_link)
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        login_btn = wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON))
        js_click(driver, login_btn)
        remove_overlay(driver)
        assert wait.until(EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON))

    def test_login_from_password_recovery_page(self, driver, registered_user):
        remove_overlay(driver)
        wait = WebDriverWait(driver, 60)
        personal_btn = wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON))
        js_click(driver, personal_btn)
        forgot_link = wait.until(EC.element_to_be_clickable(AuthLocators.FORGOT_PASSWORD_LINK))
        js_click(driver, forgot_link)
        login_link = wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_LINK_ON_FORGOT_PAGE))
        js_click(driver, login_link)
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        login_btn = wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON))
        js_click(driver, login_btn)
        remove_overlay(driver)
        assert wait.until(EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON))