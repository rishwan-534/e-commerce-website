from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class CartPage(BasePage):
    """
    Page Object for the Sauce Labs Demo Shopping Cart page.
    """
    # --- Locators ---
    CHECKOUT_BUTTON = (By.ID, "checkout")

    # Dynamic locator for item name and remove button
    ITEM_NAME_TEXT = (By.XPATH, "//div[@class='inventory_item_name' and text()='{}']")
    REMOVE_ITEM_BUTTON = (By.XPATH, "//div[text()='{}']/ancestor::div[@class='cart_item']//button[text()='Remove']")

    def __init__(self, driver):
        super().__init__(driver)

    def is_item_in_cart(self, item_name):
        """Verifies if a specific item is visible in the cart."""
        item_locator = (self.ITEM_NAME_TEXT[0], self.ITEM_NAME_TEXT[1].format(item_name))
        return self.is_visible(item_locator)

    def remove_item_from_cart(self, item_name):
        """Removes a specific item from the cart page."""
        item_locator = (self.REMOVE_ITEM_BUTTON[0], self.REMOVE_ITEM_BUTTON[1].format(item_name))
        self.click(item_locator)
        self.logger.info(f"Removed '{item_name}' from the cart.")

    def click_checkout(self):
        """Clicks the 'Checkout' button."""
        self.click(self.CHECKOUT_BUTTON)
        self.logger.info("Clicked the Checkout button.")