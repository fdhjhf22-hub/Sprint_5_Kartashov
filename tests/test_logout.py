from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import AuthLocators, ProfileLocators, MainPageLocators
from conftest import remove_overlay, js_click

class TestLogout:
    def test_logout(self, driver, registered_user):
        remove_overlay(driver)
        wait = WebDriverWait(driver, 60)
        login_main = wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON_MAIN))
        js_click(driver, login_main)
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        login_btn = wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON))
        js_click(driver, login_btn)
        wait.until(EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON))
        personal_btn = wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON))
        js_click(driver, personal_btn)
        remove_overlay(driver)
        logout_btn = wait.until(EC.element_to_be_clickable(ProfileLocators.LOGOUT_BUTTON))
        js_click(driver, logout_btn)
        assert wait.until(EC.visibility_of_element_located(AuthLocators.LOGIN_BUTTON))