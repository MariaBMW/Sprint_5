from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data import User
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators

class TestLogin:
    # Вход через кнопку "Войти в аккаунт" на главной странице сайта
    def test_login_from_main_page(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_ACCOUNT_BUTTON).click()
       
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        )
        
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(User.STATIC_EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(User.STATIC_PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        place_order_btn = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
        )
        assert place_order_btn.is_displayed()


    # Вход через кнопку "Личный кабинет"
    def test_login_from_personal_account_button(self, driver):
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        )
        
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(User.STATIC_EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(User.STATIC_PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        place_order_btn = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
        )
        assert place_order_btn.is_displayed()


    # Вход через кнопку в форме регистрации
    def test_login_from_registration_form(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_ACCOUNT_BUTTON).click()
       
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.REGISTER_LINK)
        )
       
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(RegisterPageLocators.LOGIN_LINK)
        )
        driver.find_element(*RegisterPageLocators.LOGIN_LINK).click()

        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        )
        
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(User.STATIC_EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(User.STATIC_PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        place_order_btn = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
        )
        assert place_order_btn.is_displayed()


    # Вход через кнопку в форме восстановления пароля
    def test_login_from_restore_password(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_ACCOUNT_BUTTON).click()
       
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.FORGOT_PASSWORD_LINK)
        )
       
        driver.find_element(*LoginPageLocators.FORGOT_PASSWORD_LINK).click()
        driver.find_element(*RegisterPageLocators.LOGIN_LINK).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        )
        
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(User.STATIC_EMAIL)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(User.STATIC_PASSWORD)
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

        place_order_btn = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
        )
        
        assert place_order_btn.is_displayed()








        
        
