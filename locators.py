from selenium.webdriver.common.by import By

class MainPageLocators:
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")           # Кнопка "Войти в аккаунт" на главной странице
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")              # Кнопка "Личный Кабинет" в шапке на сайте
    CONSTRUCTOR_BUTTON = (By.LINK_TEXT, "Конструктор")                                # Кнопка "Конструктор" в шапке на сайте
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']")                                   # Вкладка "Булки" в конструкторе
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")                                 # Вкладка "Соусы" в конструкторе
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")                             # Вкладка "Начинки" в конструкторе
    ACTIVE_TAB = (By.CLASS_NAME, "tab_tab_type_current__2BEPc")                       # Показатель активного раздела в конструкторе
    LOGO = (By.CLASS_NAME, "AppHeader_header__logo__2D0X2")                           # Логотип Stellar Burgers в шапке на сайте
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")              # Кнопка "Оформить заказ" на главной странице появляется у авторизованного пользователя

class RegisterPageLocators:
    NAME_INPUT = (By.XPATH, "//input[@name='name']")                                  # Поле для ввода имени на странице регистрации
    EMAIL_INPUT_REG = (By.XPATH, "(//input[@type='text' and @name='name'])[2]")       # Поле для ввода Email на странице регистрации
    PASSWORD_INPUT_REG = (By.XPATH, "//input[@name='Пароль']")                        # Поле для ввода пароля на странице регистрации
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")             # Кнопка "Зарегистрироваться" на странице регистрации
    LOGIN_LINK = (By.LINK_TEXT, "Войти")                                              # Ссылка "Войти" на странице регистрации и восстановления пароля
    ERROR_MSG_PASSWORD = (By.XPATH, "//p[contains(text(), 'Некорректный пароль')]")   # Сообщение об ошибке при невалидном пароле
    EXISTING_USER_ERROR = (By.XPATH, "//p[contains(text(), 'Такой пользователь уже существует')]")    # Сообщение об ошибке при повторной регистрации существующего пользователя

class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")                                 # Поле для ввода Email на странице авторизации
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']")                            # Поле для ввода пароля на странице авторизации
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")                             # Кнопка "Войти" на странице авторизации
    REGISTER_LINK = (By.LINK_TEXT, "Зарегистрироваться")                              # Ссылка "Зарегистрироваться" на странице авторизации
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Восстановить пароль")                      # Ссылка "Восстановить пароль" на странице авторизации           

class AccountPageLocators:
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")                            # Кнопка "Выход" на странице личного кабинета