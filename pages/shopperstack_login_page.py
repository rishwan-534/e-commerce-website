import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    """
    Page Object for the Shopper Stack Login page (shoppersstack.com).
    """
    # --- Element Locators for shoppersstack.com/user-signin ---
    USERNAME_INPUT = (By.ID, "Email")
    PASSWORD_INPUT = (By.ID, "Password")
    LOGIN_BUTTON = (By.ID, "Login")
    ERROR_MESSAGE_POPUP = (By.XPATH, "//div[starts-with(@class,'Toastify_')]//div[@role='alert']/div/following-sibling::div")
    USER_NAME = (By.XPATH, "//h3") # Element on the page after successful login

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

    def is_login_successful(self):
        """
        Checks if login was successful by looking for an element on the inventory page.
        Uses the is_visible method inherited from BasePage.
        """
        return self.is_visible(self.USER_NAME, timeout=15)

    def get_error_message(self):
        """Gets the text of the login error message."""
        if self.is_visible(self.ERROR_MESSAGE_POPUP, timeout=5):
            return self.get_text(self.ERROR_MESSAGE_POPUP)
        return "No error message found."