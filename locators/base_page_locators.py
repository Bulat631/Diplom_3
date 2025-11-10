from selenium.webdriver.common.by import By

class BasePageLocators():
    BUTTON_CONSTRUCTOR_LOCATOR = (By.XPATH, "//a[@class='AppHeader_header__link__3D_hX']") # кнопка перехода в конструктор
    BUTTON_PERSONAL_ACCOUNT_LOCATOR = (By.LINK_TEXT, "Личный Кабинет") # кнопка перехода в личный кабинет
    BUTTON_ORDER_FEED_LOCATOR = (By.XPATH, "//li[@class='undefined ml-2']/a[@class='AppHeader_header__link__3D_hX']") # кнопка перехода в ленту заказов
    OVERLAPPING_WINDOW_LOCATOR = (By.XPATH, "//section/div[@class='Modal_modal_overlay__x2ZCr']")
    OVERLAPPING_WINDOW2_LOCATOR = (By.XPATH, "//div/div/div[@class='Modal_modal_overlay__x2ZCr']")

    