import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from urls import MAIN_URL
from utils import generate_name, generate_email, generate_password
from locators import MainPageLocators, LoginPageLocators
from data import User

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(MAIN_URL)
    yield driver
    driver.quit()

@pytest.fixture
def existing_user(driver):
    driver.find_element(*MainPageLocators.LOGIN_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
    )

    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(User.STATIC_EMAIL)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(User.STATIC_PASSWORD)

    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(MainPageLocators.PLACE_ORDER_BUTTON)
    )

    


