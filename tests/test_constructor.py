from locators import ConstructorLocators

class TestConstructor:
    def test_switch_to_buns(self, driver):
        driver.find_element(*ConstructorLocators.SAUCES_SECTION).click()
        driver.find_element(*ConstructorLocators.BUNS_SECTION).click()
        active = driver.find_element(*ConstructorLocators.ACTIVE_TAB)
        assert "Булки" in active.text

    def test_switch_to_sauces(self, driver):
        driver.find_element(*ConstructorLocators.SAUCES_SECTION).click()
        active = driver.find_element(*ConstructorLocators.ACTIVE_TAB)
        assert "Соусы" in active.text

    def test_switch_to_fillings(self, driver):
        driver.find_element(*ConstructorLocators.FILLINGS_SECTION).click()
        active = driver.find_element(*ConstructorLocators.ACTIVE_TAB)
        assert "Начинки" in active.text