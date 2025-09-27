from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import User
from locators import MainPageLocators, AccountPageLocators, LoginPageLocators

class TestNavigation:
    # Переход на страницу личного кабинета по клику на "Личный кабинет"
    def test_go_to_personal_account(self, driver, existing_user):
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(AccountPageLocators.LOGOUT_BUTTON)
        )
        assert driver.find_element(*AccountPageLocators.LOGOUT_BUTTON).is_displayed()


    # Переход из личного кабинета в конструктор по клику на "Конструктор"
    def test_go_from_personal_account_to_constructor_via_constructor_btn(self, driver, existing_user):
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(AccountPageLocators.LOGOUT_BUTTON)
        )
        driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
        )
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()


    # Переход из личного кабинета в конструктор через логотип "Stellar Burgers"
    def test_go_from_personal_account_to_constructor_via_logo(self, driver, existing_user):
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(AccountPageLocators.LOGOUT_BUTTON)
        )
        driver.find_element(*MainPageLocators.LOGO).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
        )
        assert driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_displayed()


    # Выход из аккаунта по кнопке "Выход" в личном кабинете
    def test_logout(self, driver, existing_user):
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(AccountPageLocators.LOGOUT_BUTTON)
        )
        driver.find_element(*AccountPageLocators.LOGOUT_BUTTON).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        )
        assert driver.find_element(*LoginPageLocators.LOGIN_BUTTON).is_displayed()










