from selenium.webdriver.common.by import By
from locators.base_page_locators import BasePageLocators


class MainPageLocators(BasePageLocators):
    FIRST_BUN_LOCATOR = (By.XPATH, "//img[@alt='Флюоресцентная булка R2-D3']") # первая булка
    WINDOW_WITH_DETAILS_LOCATOR = (By.XPATH, "//h2[text()='Детали ингредиента']") # Окно с деталями
    BUTTON_CLOSE_WINDOW_LOCATOR = (By.XPATH, "//button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK']") # Кнопка закрытия окна
    AREA_ADD_INGREDIENT_LOCATOR = (By.XPATH, "//span[text()='Перетяните булочку сюда (низ)']") # область добавления ингредиентов
    INGREDIENT_COUNTER_LOCATOR = (By.XPATH, "//p[@class='counter_counter__num__3nue1' and text()='2']") # cчетчик ингредиента
    BUTTON_MAKING_ORDER_LOCATOR = (By.XPATH, "//button[text()='Оформить заказ']") # кнопка оформления заказа в конструкторе
    NUMBER_CREATED_ORDER_LOCATOR = (By.XPATH, "//h2[@class='Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8']") # номер созданного заказа
    TEXT_WINDOW_CREATED_ORDER_LOCATOR = (By.XPATH, "//p[text()='идентификатор заказа']") # текст в окне под номером созданного заказа
    
    
    
    