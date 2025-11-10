from selenium.webdriver.common.by import By
from locators.base_page_locators import BasePageLocators

class OrderFeedPageLocators(BasePageLocators):
    HEADER_ORDER_FEED_LOCATOR = (By.XPATH, "//h1[@class='text text_type_main-large mt-10 mb-5']") # заголовок Лента заказов
    COUNTER_COMPLETED_ORDERS_ALL_TIME_LOCATOR = (By.XPATH, "//div[@class='undefined mb-15']/p[@class='OrderFeed_number__2MbrQ text text_type_digits-large']") # количество заказаов выполненных за все время
    COUNTER_COMPLETED_ORDERS_TODAY_LOCATOR = (By.XPATH, "//div[2]/p[@class='OrderFeed_number__2MbrQ text text_type_digits-large']") # количество заказаов выполненных за сегодня
    NUMBER_ORDER_IN_WORK_LOCATOR = (By.XPATH, "//ul[@class='OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi']/li[@class='text text_type_digits-default mb-2']") # номер заказа в работе
    #                                        