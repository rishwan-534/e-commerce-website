from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage_Shopperstack(BasePage):
    """
        Page Object for the Shopper Stack Home page (shoppersstack.com).
    """
    # --- Element Locators for shoppersstack.com
    LOGIN_BUTTON = (By.ID, "loginBtn")

    def __init__(self, driver):
        # This calls the constructor of the BasePage to set up the driver, logger, etc.
        super().__init__(driver)

    def verify_home_page_title(self, expected_title):
        actual_title = self.get_title
        assert actual_title == expected_title

    def navigate_to_login_page(self):
        self.click(self.LOGIN_BUTTON)