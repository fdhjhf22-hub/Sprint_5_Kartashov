from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import ConstructorLocators

class TestConstructor:
    def test_switch_to_buns(self, driver):
        wait = WebDriverWait(driver, 15)
        # Кликаем через JS, чтобы обойти перекрытие
        sauces = wait.until(EC.presence_of_element_located(ConstructorLocators.SAUCES_SECTION))
        driver.execute_script("arguments[0].click();", sauces)
        buns = wait.until(EC.presence_of_element_located(ConstructorLocators.BUNS_SECTION))
        driver.execute_script("arguments[0].click();", buns)
        active = wait.until(EC.visibility_of_element_located(ConstructorLocators.ACTIVE_TAB))
        assert "Булки" in active.text

    def test_switch_to_sauces(self, driver):
        wait = WebDriverWait(driver, 15)
        sauces = wait.until(EC.presence_of_element_located(ConstructorLocators.SAUCES_SECTION))
        driver.execute_script("arguments[0].click();", sauces)
        active = wait.until(EC.visibility_of_element_located(ConstructorLocators.ACTIVE_TAB))
        assert "Соусы" in active.text

    def test_switch_to_fillings(self, driver):
        wait = WebDriverWait(driver, 15)
        fillings = wait.until(EC.presence_of_element_located(ConstructorLocators.FILLINGS_SECTION))
        driver.execute_script("arguments[0].click();", fillings)
        active = wait.until(EC.visibility_of_element_located(ConstructorLocators.ACTIVE_TAB))
        assert "Начинки" in active.text