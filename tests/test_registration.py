import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils import generate_email, generate_name, generate_password
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators
from data import User
from urls import REGISTER_URL

class TestRegistration:
    # Успешная регистрация нового пользователя
    def test_success_registration(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_ACCOUNT_BUTTON).click()
       
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.REGISTER_LINK)
        )
       
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(RegisterPageLocators.REGISTER_BUTTON)
        )
        
        name = generate_name()
        email = generate_email()
        password = generate_password(6)
        
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT_REG).send_keys(email)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT_REG).send_keys(password)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        
        assert driver.find_element(*LoginPageLocators.LOGIN_BUTTON).is_displayed()


    # Попытка повторной регистрации уже существующего пользователя
    def test_registration_already_existing_user(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_ACCOUNT_BUTTON).click()
       
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.REGISTER_LINK)
        )
       
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(RegisterPageLocators.REGISTER_BUTTON)
        )
        
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(User.STATIC_NAME)
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT_REG).send_keys(User.STATIC_EMAIL)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT_REG).send_keys(User.STATIC_PASSWORD)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
        
        error_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(RegisterPageLocators.EXISTING_USER_ERROR)
        )
       
        assert error_element.is_displayed()


    # Регистрация с пустым полем "Имя" при валидном email и пароле
    def test_registration_with_empty_name(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_ACCOUNT_BUTTON).click()
       
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.REGISTER_LINK)
        )
       
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(RegisterPageLocators.REGISTER_BUTTON)
        )
        
        email = generate_email()
        password = generate_password(6)
        
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT_REG).send_keys(email)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT_REG).send_keys(password)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        assert driver.current_url == REGISTER_URL


    # Регистрация с пустым полем "Email" при валидном имени и пароле
    def test_registration_no_email(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_ACCOUNT_BUTTON).click()
       
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.REGISTER_LINK)
        )
       
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(RegisterPageLocators.REGISTER_BUTTON)
        )
        
        name = generate_name()
        password = generate_password(6)
        
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT_REG).send_keys(password)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        assert driver.current_url == REGISTER_URL


    # Регистрация с невалидной почтой при валидном имене и пароле
    def test_registration_with_invalid_email(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_ACCOUNT_BUTTON).click()
       
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.REGISTER_LINK)
        )
       
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(RegisterPageLocators.REGISTER_BUTTON)
        )
        
        name = generate_name()
        email = 'invalid_email.yandex.ru'
        password = generate_password(6)
        
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT_REG).send_keys(email)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT_REG).send_keys(password)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        assert driver.current_url == REGISTER_URL


    # Регистрация с пустым паролем при валидном имени и email
    def test_registration_with_empty_password(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_ACCOUNT_BUTTON).click()
       
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.REGISTER_LINK)
        )
       
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(RegisterPageLocators.REGISTER_BUTTON)
        )
        
        name = generate_name()
        email = generate_email()
        
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT_REG).send_keys(email)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        assert driver.current_url == REGISTER_URL  

    # Регистрация с невалидным паролем менее 6 символов и валидными именем и email
    def test_registration_with_invalid_password(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_ACCOUNT_BUTTON).click()
       
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.REGISTER_LINK)
        )
       
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(RegisterPageLocators.REGISTER_BUTTON)
        )
        
        name = generate_name()
        email = generate_email()
        password = '13'
        
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT_REG).send_keys(email)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT_REG).send_keys(password)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
        
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegisterPageLocators.ERROR_MSG_PASSWORD))






    

        
