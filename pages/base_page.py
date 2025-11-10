from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.action_chains import ActionChains
from locators.base_page_locators import BasePageLocators

class BasePage():

    def __init__(self, driver: WebDriver):
        self.driver = driver

    def search_element(self, locator):
        return self.driver.find_element(*locator)
    
    def click_on_element(self, locator):
        self.search_element(locator).click()

    def get_element_text(self, locator):
        return self.search_element(locator).text
    
    def set_field(self, locator, value):
        self.driver.find_element(*locator).send_keys(value)

    def open_url(self, url):
        self.driver.get(url)

    def wait_url(self, url):
        return WebDriverWait(self.driver, 5).until(expected_conditions.url_to_be(url))

    def drag_and_drop_element(self, source_locator, target_locator):
        """
        Перетаскивает элемент из source_locator в target_locator с использованием JavaScript.
        :param source_locator: Локатор элемента, который нужно перетащить.
        :param target_locator: Локатор элемента, куда нужно перетащить.
        """
        #self.find_element_with_wait(source_locator)
        #self.find_element_with_wait(target_locator)

        element_from = self.driver.find_element(*source_locator)
        element_to = self.driver.find_element(*target_locator)

        self.driver.execute_script("""
            var source = arguments[0];
            var target = arguments[1];

            var evt = document.createEvent("DragEvent");
            evt.initMouseEvent("dragstart", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
            source.dispatchEvent(evt);

            evt = document.createEvent("DragEvent");
            evt.initMouseEvent("dragenter", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
            target.dispatchEvent(evt);

            evt = document.createEvent("DragEvent");
            evt.initMouseEvent("dragover", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
            target.dispatchEvent(evt);

            evt = document.createEvent("DragEvent");
            evt.initMouseEvent("drop", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
            target.dispatchEvent(evt);

            evt = document.createEvent("DragEvent");
            evt.initMouseEvent("dragend", true, true, window, 0, 0, 0, 0, 0, false, false, false, false, 0, null);
            source.dispatchEvent(evt);
        """, element_from, element_to)

    def wait_visibility_element(self, locator):
        return WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(locator))
    
    def wait_clickable_element(self, locator):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(locator))
    
    def wait_invisibility_element(self,locator):
        return WebDriverWait(self.driver, 10).until(expected_conditions.invisibility_of_element_located(locator))
    
    def wait_visibility_and_click(self, visibility_element, element_for_click):
        self.wait_visibility_element(visibility_element)
        self.click_on_element(element_for_click)

    def wait_invisibility_and_click(self, invisibility_element, element_for_click):
        self.wait_invisibility_element(invisibility_element)
        self.click_on_element(element_for_click)

    def click_button_constructor(self):
        self.wait_invisibility_element(BasePageLocators.OVERLAPPING_WINDOW_LOCATOR)
        self.wait_invisibility_and_click(BasePageLocators.OVERLAPPING_WINDOW2_LOCATOR, BasePageLocators.BUTTON_CONSTRUCTOR_LOCATOR)

    def click_button_order_feed(self):
        self.wait_invisibility_element(BasePageLocators.OVERLAPPING_WINDOW_LOCATOR)
        self.wait_invisibility_and_click(BasePageLocators.OVERLAPPING_WINDOW2_LOCATOR, BasePageLocators.BUTTON_ORDER_FEED_LOCATOR)

    
        