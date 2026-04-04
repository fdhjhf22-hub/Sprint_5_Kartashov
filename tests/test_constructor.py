from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import ConstructorLocators
from conftest import remove_overlay, js_click

class TestConstructor:
    def test_switch_to_buns(self, driver):
        remove_overlay(driver)
        wait = WebDriverWait(driver, 30)
        sauces = wait.until(EC.presence_of_element_located(ConstructorLocators.SAUCES_SECTION))
        js_click(driver, sauces)
        buns = wait.until(EC.presence_of_element_located(ConstructorLocators.BUNS_SECTION))
        js_click(driver, buns)
        active = wait.until(EC.visibility_of_element_located(ConstructorLocators.ACTIVE_TAB))
        assert "Булки" in active.text

    def test_switch_to_sauces(self, driver):
        remove_overlay(driver)
        wait = WebDriverWait(driver, 30)
        sauces = wait.until(EC.presence_of_element_located(ConstructorLocators.SAUCES_SECTION))
        js_click(driver, sauces)
        active = wait.until(EC.visibility_of_element_located(ConstructorLocators.ACTIVE_TAB))
        assert "Соусы" in active.text

    def test_switch_to_fillings(self, driver):
        remove_overlay(driver)
        wait = WebDriverWait(driver, 30)
        fillings = wait.until(EC.presence_of_element_located(ConstructorLocators.FILLINGS_SECTION))
        js_click(driver, fillings)
        active = wait.until(EC.visibility_of_element_located(ConstructorLocators.ACTIVE_TAB))
        assert "Начинки" in active.text