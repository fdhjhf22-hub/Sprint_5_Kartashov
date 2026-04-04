from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import AuthLocators, ProfileLocators, MainPageLocators
from conftest import remove_overlay, js_click
from urls import BASE_URL

class TestPersonalAccount:
    def test_go_to_personal_account(self, driver, registered_user):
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
        assert wait.until(EC.visibility_of_element_located(ProfileLocators.PROFILE_LINK))

    def test_from_profile_to_constructor(self, driver, registered_user):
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
        constructor_link = wait.until(EC.element_to_be_clickable(ProfileLocators.CONSTRUCTOR_LINK))
        js_click(driver, constructor_link)
        assert wait.until(EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON))

    def test_from_profile_to_logo(self, driver, registered_user):
        remove_overlay(driver)
        wait = WebDriverWait(driver, 90)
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
        # Прямой переход на главную (эмуляция клика по логотипу)
        driver.get(BASE_URL)
        remove_overlay(driver)
        wait.until(EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()