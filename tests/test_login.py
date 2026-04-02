from locators import AuthLocators, MainPageLocators

class TestLogin:
    def test_login_from_main_button(self, driver, registered_user):
        driver.find_element(*AuthLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*AuthLocators.LOGIN_BUTTON).click()
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()

    def test_login_from_personal_account_button(self, driver, registered_user):
        driver.find_element(*AuthLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*AuthLocators.LOGIN_BUTTON).click()
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()

    def test_login_from_register_page(self, driver, registered_user):
        driver.find_element(*AuthLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*AuthLocators.REGISTER_LINK).click()
        driver.find_element(*AuthLocators.LOGIN_LINK_ON_REGISTER_PAGE).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*AuthLocators.LOGIN_BUTTON).click()
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()

    def test_login_from_password_recovery_page(self, driver, registered_user):
        driver.find_element(*AuthLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*AuthLocators.FORGOT_PASSWORD_LINK).click()
        driver.find_element(*AuthLocators.LOGIN_LINK_ON_FORGOT_PAGE).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*AuthLocators.LOGIN_BUTTON).click()
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()