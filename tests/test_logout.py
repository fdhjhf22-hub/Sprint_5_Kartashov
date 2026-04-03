from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import AuthLocators, ProfileLocators
from conftest import close_modal
import time

class TestLogout:
    def test_logout(self, driver, registered_user):
        driver.refresh()
        wait = WebDriverWait(driver, 10)
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON_MAIN)).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON)).click()
        
        close_modal(driver)
        time.sleep(1)
        
        wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON)).click()
        close_modal(driver)
        time.sleep(1)
        
        wait.until(EC.element_to_be_clickable(ProfileLocators.LOGOUT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthLocators.LOGIN_BUTTON))
        assert driver.find_element(*AuthLocators.LOGIN_BUTTON).is_displayed()