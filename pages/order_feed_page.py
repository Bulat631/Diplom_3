from selenium.webdriver.chrome.webdriver import WebDriver
from pages.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators

class OrderFeedPage(BasePage):
    
    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def wait_order_feed_page_load(self):
        return self.wait_visibility_element(OrderFeedPageLocators.COUNTER_COMPLETED_ORDERS_ALL_TIME_LOCATOR)

    def wait_visibility_order_in_work(self):
        return self.wait_visibility_element(OrderFeedPageLocators.NUMBER_ORDER_IN_WORK_LOCATOR)

    def get_quantity_completed_orders_all_time(self):
        return self.get_element_text(OrderFeedPageLocators.COUNTER_COMPLETED_ORDERS_ALL_TIME_LOCATOR)

    def get_quantity_completed_orders_today(self):
        return self.get_element_text(OrderFeedPageLocators.COUNTER_COMPLETED_ORDERS_TODAY_LOCATOR)
    
    def get_number_in_work(self):
        number = self.get_element_text(OrderFeedPageLocators.NUMBER_ORDER_IN_WORK_LOCATOR)
        return number[1:]
    


    
