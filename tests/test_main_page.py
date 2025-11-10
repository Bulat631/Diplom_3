import allure
from selenium.webdriver.chrome.webdriver import WebDriver
from data.data import Urls
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from locators.main_page_locators import MainPageLocators
from locators.order_feed_page_locators import OrderFeedPageLocators



class TestMainPage:
    @allure.title('Проверка перехода при клике по кнопке Конструктор')
    @allure.description('Кликаем на кнопку конструктор и проверяем что отркылась страница конструктора бургера')
    def test_main_page_click_on_button_constructor(self, driver: WebDriver):
        main_page = MainPage(driver)
        main_page.open_url(Urls.LOGIN_URL)
        main_page.click_button_constructor()
        assert main_page.wait_main_page_load()

    @allure.title('Проверка перехода при клике по кнопке Лента заказов')
    @allure.description('Кликаем на кнопку Лента заказов и проверяем что открылась лента заказов')
    def test_main_page_click_on_button_order_feed(self, driver: WebDriver):
        main_page = MainPage(driver)
        main_page.open_main_url()
        main_page.click_button_order_feed()
        order_page = OrderFeedPage(driver)

        assert order_page.wait_order_feed_page_load()

    @allure.title('Проверка перехода при клике на ингредиент')
    @allure.description('Кликаем на ингредиент и проверяем что открылось окно с деталями')
    def test_main_page_click_on_ingredient(self, driver: WebDriver):
        main_page = MainPage(driver)
        main_page.open_main_url()
        main_page.wait_main_page_load()
        main_page.click_on_first_bun()

        assert main_page.wait_visibility_window_with_details()

    @allure.title('Проверка закрытия окна с деталями ингредиента')
    @allure.description('Открываем окно с деталями, кликаем на крестик и проверяем что окно закрылось')
    def test_main_page_close_window_with_details(self, driver: WebDriver):
        main_page = MainPage(driver)
        main_page.open_main_url()
        main_page.click_on_first_bun()
        main_page.wait_visibility_window_with_details()
        main_page.click_button_close_window()

        assert main_page.wait_main_page_load()

    @allure.title('Проверка увеличение счетчика при добавлении элемента в заказ')
    @allure.description('Добавляем булку к бургеру и проверяем что счетчик ингредиента изменился')
    def test_main_page_increasing_counter_after_add_ingredient(self, driver: WebDriver):
        main_page = MainPage(driver)
        main_page.open_main_url()
        main_page.wait_main_page_load
        main_page.add_ingredient(MainPageLocators.FIRST_BUN_LOCATOR)
        
        assert main_page.wait_visibility_element(MainPageLocators.INGREDIENT_COUNTER_LOCATOR)