from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import AuthLocators, ProfileLocators, MainPageLocators
from conftest import close_modal
import time

class TestPersonalAccount:
    def test_go_to_personal_account(self, driver, registered_user):
        driver.refresh()
        wait = WebDriverWait(driver, 15)
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON_MAIN)).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON)).click()

        close_modal(driver)
        time.sleep(1)

        wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON)).click()
        close_modal(driver)
        time.sleep(1)

        wait.until(EC.visibility_of_element_located(ProfileLocators.PROFILE_LINK))
        assert driver.find_element(*ProfileLocators.PROFILE_LINK).is_displayed()

    def test_from_profile_to_constructor(self, driver, registered_user):
        driver.refresh()
        wait = WebDriverWait(driver, 15)
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON_MAIN)).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON)).click()

        close_modal(driver)
        time.sleep(1)

        wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON)).click()
        close_modal(driver)
        time.sleep(1)

        wait.until(EC.element_to_be_clickable(ProfileLocators.CONSTRUCTOR_LINK)).click()
        
        wait2 = WebDriverWait(driver, 20)
        wait2.until(EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()

    def test_from_profile_to_logo(self, driver, registered_user):
        driver.refresh()
        wait = WebDriverWait(driver, 15)
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON_MAIN)).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON)).click()

        close_modal(driver)
        time.sleep(1)

        wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON)).click()
        close_modal(driver)
        time.sleep(1)

        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGO)).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()