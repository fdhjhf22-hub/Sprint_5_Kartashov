from locators import AuthLocators, ProfileLocators, MainPageLocators

class TestPersonalAccount:
    def test_go_to_personal_account(self, driver, registered_user):
        driver.find_element(*AuthLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*AuthLocators.LOGIN_BUTTON).click()
        driver.find_element(*AuthLocators.PERSONAL_ACCOUNT_BUTTON).click()
        assert driver.find_element(*ProfileLocators.PROFILE_LINK).is_displayed()

    def test_from_profile_to_constructor(self, driver, registered_user):
        driver.find_element(*AuthLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*AuthLocators.LOGIN_BUTTON).click()
        driver.find_element(*AuthLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*ProfileLocators.CONSTRUCTOR_LINK).click()
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()

    def test_from_profile_to_logo(self, driver, registered_user):
        driver.find_element(*AuthLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*AuthLocators.LOGIN_BUTTON).click()
        driver.find_element(*AuthLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*MainPageLocators.LOGO).click()
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()