import allure

from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage(BasePage):
    """
    Page Object for the Sauce Labs Demo Inventory/Products page.
    """
    # --- Locators ---
    PAGE_TITLE = (By.CLASS_NAME, "title")
    SHOPPING_CART_ICON = (By.ID, "shopping_cart_container")
    SHOPPING_CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    INVENTORY_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")

    APP_LOGO = (By.CLASS_NAME, "app_logo")
    SIDE_MENU_ABOUT_LINK = (By.ID, "about_sidebar_link")
    FOOTER_TEXT = (By.CLASS_NAME, "footer_copy")

    # Dynamic locator for product-specific buttons
    ADD_TO_CART_BUTTON = (By.XPATH,
                          "//div[text()='{}']/ancestor::div[@class='inventory_item']//button[text()='Add to cart']")
    REMOVE_BUTTON = (By.XPATH, "//div[text()='{}']/ancestor::div[@class='inventory_item']//button[text()='Remove']")

    # Locators for the menu and footer
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    TWITTER_LINK = (By.LINK_TEXT, "Twitter")
    FACEBOOK_LINK = (By.LINK_TEXT, "Facebook")
    LINKEDIN_LINK = (By.LINK_TEXT, "LinkedIn")

    def __init__(self, driver):
        super().__init__(driver)

    def is_inventory_page_displayed(self):
        """Verifies if the inventory page is displayed by checking for the title."""
        if self.is_visible(self.PAGE_TITLE):
            return "PRODUCTS" in self.get_text(self.PAGE_TITLE).upper()
        return False

    def add_item_to_cart(self, item_name):
        """Adds a specific item to the cart by its name."""
        item_locator = (self.ADD_TO_CART_BUTTON[0], self.ADD_TO_CART_BUTTON[1].format(item_name))
        self.click(item_locator)
        self.logger.info(f"Clicked 'Add to Cart' for item: {item_name}")

    def remove_item_from_inventory(self, item_name):
        """Clicks the 'Remove' button for a specific item on the inventory page."""
        item_locator = (self.REMOVE_BUTTON[0], self.REMOVE_BUTTON[1].format(item_name))
        self.click(item_locator)
        self.logger.info(f"Clicked 'Remove' for item: {item_name}")

    def wait_for_cart_badge_to_update(self, expected_count_str, timeout=5):
        """Waits for the shopping cart badge to be visible and contain the expected number."""
        try:
            self.logger.info(f"Waiting for cart badge to show '{expected_count_str}'...")
            WebDriverWait(self.driver, timeout).until(
                EC.text_to_be_present_in_element(self.SHOPPING_CART_BADGE, expected_count_str)
            )
            return True
        except:
            return False

    def is_cart_badge_visible(self):
        """Checks if the cart badge is visible at all."""
        return self.is_visible(self.SHOPPING_CART_BADGE, timeout=2)

    def sort_products(self, sort_option_text):
        """Selects an option from the product sort dropdown."""
        sort_element = self.wait_for_element(self.SORT_DROPDOWN)
        Select(sort_element).select_by_visible_text(sort_option_text)
        self.logger.info(f"Sorted products by '{sort_option_text}'")

    def get_product_names(self):
        """Returns a list of all product names currently displayed on the page."""
        product_elements = self.driver.find_elements(*self.INVENTORY_ITEM_NAMES)
        return [element.text for element in product_elements]

    def click_social_link(self, social_media):
        """Clicks on a social media link in the footer."""
        locator_map = {
            "twitter": self.TWITTER_LINK,
            "facebook": self.FACEBOOK_LINK,
            "linkedin": self.LINKEDIN_LINK
        }
        self.scroll_to_element(locator_map[social_media])
        self.click(locator_map[social_media])
        self.logger.info(f"Clicked on {social_media} link.")

    def click_shopping_cart(self):
        """Navigates to the shopping cart page."""
        self.click(self.SHOPPING_CART_ICON)

    def logout(self):
        """Logs out of the application."""
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
        self.logger.info("User logged out successfully.")


    @allure.step("Check if the app logo is visible")
    def is_app_logo_visible(self) -> bool:
        """Returns True if the main app logo is displayed, False otherwise."""
        self.logger.info("Checking visibility of the app logo.")
        return self.is_visible(self.APP_LOGO)

    @allure.step("Click the 'About' link in the side menu")
    def click_about_link(self):
        """Opens the side menu and clicks the 'About' link."""
        self.click(self.MENU_BUTTON)
        self.click(self.SIDE_MENU_ABOUT_LINK) # Assumes menu is open after first click
        self.logger.info("Clicked 'About' link in the side menu.")

    @allure.step("Get the source URL of a product's image")
    def get_product_image_src(self, item_name: str) -> str:
        """Finds a product by its name and returns the src attribute of its image."""
        # This locator finds the <img> tag within the div that contains the item name
        image_locator = (By.XPATH, f"//div[text()='{item_name}']/ancestor::div[@class='inventory_item_label']/preceding-sibling::a/img")
        self.logger.info(f"Getting image source for item '{item_name}'.")
        # This new method will require a new function in BasePage
        return self.get_attribute(image_locator, "src")

    @allure.step("Get the footer text")
    def get_footer_text(self) -> str:
        """Returns the copyright text from the page footer."""
        self.logger.info("Getting text from the page footer.")
        self.scroll_to_element(self.FOOTER_TEXT)
        return self.get_text(self.FOOTER_TEXT)