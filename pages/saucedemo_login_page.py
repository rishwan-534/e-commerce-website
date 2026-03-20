import time

from selenium.webdriver.common.by import By
from pages.login_page import LoginPage

class HomePage(LoginPage):
    """Page object for the sauce demo inventory page"""

    DROPDOWN_MENU=(By.XPATH,'//div//select[@class="product_sort_container"]')
    SELECT_OPTION1=(By.XPATH,'//div[@class="inventory_item_name "][1]')
    ALL_OPTIONS=(By.XPATH,'//div[@class="inventory_item_name "]')
    ADD_TO_CART_BUTTON=(By.XPATH,'//button[@class="btn btn_primary btn_small btn_inventory "]')
    CART_ICON=(By.XPATH,'//a[@class="shopping_cart_link"]')
    CART_COUNT=(By.XPATH,'//a[@class="shopping_cart_link"]/span')
    REMOVE_ITEM=(By.XPATH,'//button[@class ="btn btn_secondary btn_small btn_inventory "]')
    REMOVE_FROM_CART=(By.XPATH,'//button[@class="btn btn_secondary btn_small cart_button"]')

    def __init__(self,driver):
        super().__init__(driver)

    def product_list(self):
        self.logger.info("First displayed option")
        first_option=self.get_text(self.SELECT_OPTION1)
        return first_option

    def selecting_dropdown(self,text):
        self.logger.info("Selecting the dropdown")
        self.select_dropdown_by_value(self.DROPDOWN_MENU,text)
        time.sleep(3)

    def adding_to_cart(self):
        self.logger.info("Attempting to add an item to the cart")
        self.click(self.ADD_TO_CART_BUTTON)

    def removing_item(self):
        self.logger.info("Attempting to remove an item in the inventory page")
        self.click(self.REMOVE_ITEM)

    def inspecting_cart(self):
        self.logger.info("Fetching the cart count")
        items=self.get_text(self.CART_COUNT)
        return items

    def clicking_cart(self):
        self.logger.info("Attempting to click the cart")
        self.click(self.CART_ICON)

    def removing_from_cart(self):
        self.logger.info("Attempting to remove an item from the cart")
        self.click(self.REMOVE_FROM_CART)





