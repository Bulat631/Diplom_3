from selenium.webdriver.common.by import By
from locators.base_page_locators import BasePageLocators


class LoginPageLocators(BasePageLocators):
    EMAIL_INPUT_LOCATOR = (By.XPATH, "//input[@class='text input__textfield text_type_main-default' and @name='name']") # поле ввода email
    PASSWORD_INPUT_LOCATOR = (By.XPATH, "//input[@class='text input__textfield text_type_main-default' and @name='Пароль']") # поле ввода пароля
    BUTTON_LOGIN_LOCATOR = (By.XPATH, "//button[text()='Войти']") # кнопка "Войти"