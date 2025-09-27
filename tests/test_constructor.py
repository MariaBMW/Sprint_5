from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators


class TestConstructor:
    # Переход к разделу "Булки"
    def test_switch_buns_tab(self, driver):
        driver.find_element(*MainPageLocators.FILLINGS_TAB).click()
        driver.find_element(*MainPageLocators.BUNS_TAB).click()
        assert "Булки" in driver.find_element(*MainPageLocators.ACTIVE_TAB).text

    # Переход к разделу "Соусы"
    def test_switch_sauces_tab(self, driver):
        driver.find_element(*MainPageLocators.SAUCES_TAB).click()
        assert "Соусы" in driver.find_element(*MainPageLocators.ACTIVE_TAB).text

    # Переход к разделу "Начинки"
    def test_switch_fillings_tab(self, driver):
        driver.find_element(*MainPageLocators.FILLINGS_TAB).click()
        assert "Начинки" in driver.find_element(*MainPageLocators.ACTIVE_TAB).text


    


