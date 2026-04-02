from locators import AuthLocators, ProfileLocators

class TestLogout:
    def test_logout(self, driver, registered_user):
        driver.find_element(*AuthLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*AuthLocators.LOGIN_BUTTON).click()
        driver.find_element(*AuthLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*ProfileLocators.LOGOUT_BUTTON).click()
        assert driver.find_element(*AuthLocators.LOGIN_BUTTON).is_displayed()