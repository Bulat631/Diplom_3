from selenium.webdriver.chrome.webdriver import WebDriver
from pages.base_page import BasePage
from data.generation_data import generation_email, generation_password
from locators.registration_page_locators import RegistrationPageLocators
from data.data import Urls


class RegistrationPage(BasePage):
    
    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def set_name(self):
        self.search_element(RegistrationPageLocators.NAME_INPUT_LOCATOR).send_keys("User")

    def set_email(self, email):
        self.search_element(RegistrationPageLocators.EMAIL_INPUT_LOCATOR).send_keys(email)
        
    def set_password(self, password):
        self.search_element(RegistrationPageLocators.PASSWORD_INPUT_LOCATOR).send_keys(password)

    def click_on_button_registration(self):
        self.click_on_element(RegistrationPageLocators.BUTTON_REGISTRATION_LOCATOR)

    def registration_test_user(self):
        email = generation_email()
        password = generation_password()
        self.open_url(Urls.REGISTRATION_URL)
        self.wait_visibility_element(RegistrationPageLocators.NAME_INPUT_LOCATOR)
        self.set_name()
        self.set_email(email)
        self.set_password(password)
        self.wait_clickable_element(RegistrationPageLocators.BUTTON_REGISTRATION_LOCATOR)
        self.wait_invisibility_element(RegistrationPageLocators.OVERLAPPING_WINDOW_LOCATOR)
        self.wait_invisibility_element(RegistrationPageLocators.OVERLAPPING_WINDOW2_LOCATOR)
        self.click_on_button_registration()
        self.wait_url(Urls.LOGIN_URL)
        return email, password