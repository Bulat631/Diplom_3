
from selenium.webdriver.chrome.webdriver import WebDriver
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from locators.main_page_locators import MainPageLocators


from data.data import Urls

class LoginPage(BasePage):
    
    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def open_login_url(self):
        self.open_url(Urls.LOGIN_URL)

    def set_email(self, email):
        self.search_element(LoginPageLocators.EMAIL_INPUT_LOCATOR).send_keys(email)
        
    def set_password(self, password):
        self.search_element(LoginPageLocators.PASSWORD_INPUT_LOCATOR).send_keys(password)

    def click_on_button_login(self):
        self.click_on_element(LoginPageLocators.BUTTON_LOGIN_LOCATOR)

    def authorization_test_user(self, email, password):
        self.set_email(email)
        self.set_password(password)
        self.click_on_button_login()
        self.wait_visibility_element(MainPageLocators.FIRST_BUN_LOCATOR)
        
