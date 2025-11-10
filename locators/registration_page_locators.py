from selenium.webdriver.common.by import By
from locators.base_page_locators import BasePageLocators

class RegistrationPageLocators(BasePageLocators):
    NAME_INPUT_LOCATOR = (By.XPATH, "//fieldset[1]//input[@class='text input__textfield text_type_main-default']") # поле ввода имени
    EMAIL_INPUT_LOCATOR = (By.XPATH, "//fieldset[2]//input[@class='text input__textfield text_type_main-default']") # поле вводе email
    PASSWORD_INPUT_LOCATOR = (By.XPATH, "//input[@class='text input__textfield text_type_main-default' and @name='Пароль']") # поле ввода пароля
    BUTTON_REGISTRATION_LOCATOR = (By.XPATH, "//button[text()='Зарегистрироваться']") # кнопка "Зарегистрироваться"