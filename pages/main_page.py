from selenium.webdriver.chrome.webdriver import WebDriver
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from data.data import Urls

class MainPage(BasePage):
    
    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def open_main_url(self):
        self.open_url(Urls.MAIN_URL)

    def wait_main_page_load(self):
        return self.wait_visibility_element(MainPageLocators.FIRST_BUN_LOCATOR)

    def wait_visibility_window_with_details(self):
        return self.wait_visibility_element(MainPageLocators.WINDOW_WITH_DETAILS_LOCATOR)

    def click_button_close_window(self):
        self.wait_invisibility_element(MainPageLocators.OVERLAPPING_WINDOW2_LOCATOR)
        self.wait_clickable_element(MainPageLocators.BUTTON_CLOSE_WINDOW_LOCATOR)
        self.click_on_element(MainPageLocators.BUTTON_CLOSE_WINDOW_LOCATOR)

    def click_on_first_bun(self):
        self.wait_invisibility_element(MainPageLocators.OVERLAPPING_WINDOW_LOCATOR)
        self.wait_invisibility_element(MainPageLocators.OVERLAPPING_WINDOW2_LOCATOR)
        self.click_on_element(MainPageLocators.FIRST_BUN_LOCATOR)

    def add_ingredient(self, ingredient_locator):
        self.drag_and_drop_element(ingredient_locator, MainPageLocators.AREA_ADD_INGREDIENT_LOCATOR)

    def get_number_created_order(self):
        self.wait_clickable_element(MainPageLocators.BUTTON_CLOSE_WINDOW_LOCATOR)
        self.get_element_text(MainPageLocators.NUMBER_CREATED_ORDER_LOCATOR)

    def create_test_order(self):
        self.add_ingredient(MainPageLocators.FIRST_BUN_LOCATOR)
        self.click_on_element(MainPageLocators.BUTTON_MAKING_ORDER_LOCATOR)
        self.wait_invisibility_element(MainPageLocators.OVERLAPPING_WINDOW2_LOCATOR)
        
        
        
    
        

    