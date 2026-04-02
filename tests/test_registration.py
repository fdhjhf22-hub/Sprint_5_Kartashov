from locators import AuthLocators
from generators import generate_name, generate_email, generate_password

class TestRegistration:
    def test_successful_registration(self, driver):
        driver.find_element(*AuthLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*AuthLocators.REGISTER_LINK).click()
        driver.find_element(*AuthLocators.NAME_INPUT).send_keys(generate_name())
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys(generate_password())
        driver.find_element(*AuthLocators.REGISTER_BUTTON).click()
        assert driver.find_element(*AuthLocators.LOGIN_BUTTON).is_displayed()

    def test_password_error(self, driver):
        driver.find_element(*AuthLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*AuthLocators.REGISTER_LINK).click()
        driver.find_element(*AuthLocators.NAME_INPUT).send_keys(generate_name())
        driver.find_element(*AuthLocators.EMAIL_INPUT).send_keys(generate_email())
        driver.find_element(*AuthLocators.PASSWORD_INPUT).send_keys("123")
        driver.find_element(*AuthLocators.REGISTER_BUTTON).click()
        assert driver.find_element(*AuthLocators.PASSWORD_ERROR).is_displayed()