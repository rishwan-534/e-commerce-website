# pages/login_page.py
import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage # Import the BasePage

class LoginPage(BasePage): # Make LoginPage inherit from BasePage
    """
    Page Object for the Sauce Labs Demo login page ("https://tutorialsninja.com/demo/index.php?route=account/login").
    """
    # --- Element Locators for "https://tutorialsninja.com/demo/index.php?route=account/login" ---
    MY_ACCOUNT_BUTTON = ( By.XPATH, "//span[text()='My Account']")
    LOGIN_CLICK = ( By.LINK_TEXT, "Login")
    USERNAME_INPUT = (By.ID, "input-email")
    PASSWORD_INPUT = (By.ID, "input-password")
    LOGIN_BUTTON = (By.XPATH, "//input[@value='Login']")
    ERROR_MESSAGE_CONTAINER = (By.XPATH, "//div[contains(@class,'alert-danger')]")
    INVENTORY_PAGE_HEADER = (By.LINK_TEXT, "Edit your account information") # Element on the page after successful login

    def __init__(self, driver):
        # This calls the constructor of the BasePage to set up the driver, logger, etc.
        super().__init__(driver)

    def login(self, username, password):
        """
        Performs a full login action using methods inherited from BasePage.
        """
        self.logger.info(f"Attempting to log in with username: {username}")
        self.send_keys(self.USERNAME_INPUT, username)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        # Note: We don't need to return True/False. If any step fails, an exception will be raised.

    def is_login_successful(self):
        """
        Checks if login was successful by looking for an element on the inventory page.
        Uses the is_visible method inherited from BasePage.
        """
        return self.is_visible(self.INVENTORY_PAGE_HEADER, timeout=5)

    def get_error_message(self):
        """Gets the text of the login error message."""
        if self.is_visible(self.ERROR_MESSAGE_CONTAINER, timeout=5):
            # Uses the get_text method inherited from BasePage
            return self.get_text(self.ERROR_MESSAGE_CONTAINER)
        return "No error message found."

        # In the LoginPage class

    @allure.step("Get placeholder text of the username field")
    def get_username_placeholder(self) -> str:
        """Returns the placeholder attribute text of the username input field."""
        self.logger.info("Getting placeholder text from username input.")
        # This new method will require a new function in BasePage
        return self.get_attribute(self.USERNAME_INPUT, "placeholder")