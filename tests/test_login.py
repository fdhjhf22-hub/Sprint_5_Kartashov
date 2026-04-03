from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import AuthLocators, MainPageLocators

class TestLogin:
    def test_login_from_main_button(self, driver, registered_user):
        driver.refresh()
        wait = WebDriverWait(driver, 10)
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON_MAIN)).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()

    def test_login_from_personal_account_button(self, driver, registered_user):
        driver.refresh()
        wait = WebDriverWait(driver, 10)
        wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON)).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()

    def test_login_from_register_page(self, driver, registered_user):
        driver.refresh()
        wait = WebDriverWait(driver, 10)
        wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthLocators.REGISTER_LINK)).click()
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_LINK_ON_REGISTER_PAGE)).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()

    def test_login_from_password_recovery_page(self, driver, registered_user):
        driver.refresh()
        wait = WebDriverWait(driver, 10)
        wait.until(EC.element_to_be_clickable(AuthLocators.PERSONAL_ACCOUNT_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthLocators.FORGOT_PASSWORD_LINK)).click()
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_LINK_ON_FORGOT_PAGE)).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        wait.until(EC.element_to_be_clickable(AuthLocators.LOGIN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()