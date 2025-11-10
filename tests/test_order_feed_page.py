import allure
from selenium.webdriver.chrome.webdriver import WebDriver
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from pages.registration_page import RegistrationPage
from locators.main_page_locators import MainPageLocators
from locators.order_feed_page_locators import OrderFeedPageLocators

class TestOrderFeedPage():
    @allure.title('Проверка что при создании нового заказа счётчик «Выполнено за всё время» увеличивается.')
    @allure.description('Создаем заказа и проверяем что число в счетчике «Выполнено за всё время» увеличилось')
    def test_order_feed_page_increasing_counter_completed_orders_all_time(self, driver: WebDriver):
        registration_page = RegistrationPage(driver)
        email, password = registration_page.registration_test_user()
        login_page = LoginPage(driver)
        login_page.authorization_test_user(email, password)
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.click_button_order_feed()
        order_feed_page.wait_order_feed_page_load()
        quantity_before = order_feed_page.get_quantity_completed_orders_all_time()
        order_feed_page.click_button_constructor()
        main_page = MainPage(driver)
        main_page.create_test_order()
        main_page.click_button_close_window()
        main_page.click_button_order_feed()
        order_feed_page.wait_order_feed_page_load()
        quantity_after = order_feed_page.get_quantity_completed_orders_all_time()

        assert int(quantity_before) + 1 == int(quantity_after)

    @allure.title('Проверка что при создании нового заказа счётчик «Выполнено за сегодня» увеличивается.')
    @allure.description('Создаем заказа и проверяем что число в счетчике «Выполнено за сегодня» увеличилось')
    def test_order_feed_page_increasing_counter_completed_orders_today(self, driver: WebDriver):
        registration_page = RegistrationPage(driver)
        email, password = registration_page.registration_test_user()
        login_page = LoginPage(driver)
        login_page.authorization_test_user(email, password)
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.click_button_order_feed()
        order_feed_page.wait_order_feed_page_load()
        quantity_before = order_feed_page.get_quantity_completed_orders_today()
        order_feed_page.click_button_constructor()
        main_page = MainPage(driver)
        main_page.create_test_order()
        main_page.click_button_close_window()
        main_page.click_button_order_feed()
        order_feed_page.wait_order_feed_page_load()
        quantity_after = order_feed_page.get_quantity_completed_orders_today()

        assert int(quantity_before) + 1 == int(quantity_after)

    @allure.title('Проверка что при создании нового заказа его номер появляется в разделе В работе.')
    @allure.description('Создаем заказ и проверяем что его номер появился в разделе В работе')
    def test_order_feed_page_order_number_displayed_in_work(self, driver: WebDriver):
        registration_page = RegistrationPage(driver)
        email, password = registration_page.registration_test_user()
        login_page = LoginPage(driver)
        login_page.authorization_test_user(email, password)
        main_page = MainPage(driver)
        main_page.create_test_order()
        number_order = main_page.get_element_text(MainPageLocators.NUMBER_CREATED_ORDER_LOCATOR)
        main_page.click_button_close_window()
        main_page.click_button_order_feed()
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.wait_visibility_order_in_work()
        number_in_work = order_feed_page.get_number_in_work()
        
        assert number_order == number_in_work
    