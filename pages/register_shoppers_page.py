# pages/login_page.py
from time import sleep

import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage # Import the BasePage

class RegisterPage(BasePage): # Make LoginPage inherit from BasePage
    """
    Page Object for the Sauce Labs Demo login page (saucedemo.com).
    """
    # --- Element Locators for saucedemo.com ---
    SIGN_IN_BUTTON = (By.XPATH, "//span[.='Create Account']")
    USERNAME_INPUT = (By.ID, "First Name")
    LASTNAME_INPUT = (By.ID, "Last Name")
    GENDER_INPUT = (By.ID, "Male")
    PHONE_INPUT = (By.ID, "Phone Number")
    EMAIL_INPUT = (By.ID, "Email Address")
    PASSWORD_INPUT = (By.ID, "Password")
    CONFIRM_PASSWORD_INPUT = (By.ID, "Confirm Password")
    TERMS_OF_SERVICE = (By.ID, "Terms and Conditions")

    REGISTER_BUTTON = (By.XPATH, '//button[@id="Register"]')
  # Element on the page after successful login

    def __init__(self, driver):
        # This calls the constructor of the BasePage to set up the driver, logger, etc.
        super().__init__(driver)

    def register(self, username, password,lastname, phone, email, cnfpassword):
        """
        Performs a full login action using methods inherited from BasePage.
        """
        self.logger.info(f"Attempting to log in with username: {username}")
        self.click(self.SIGN_IN_BUTTON)
        self.send_keys(self.USERNAME_INPUT, username)
        self.send_keys(self.LASTNAME_INPUT, lastname)
        self.click(self.GENDER_INPUT)
        self.send_keys(self.PHONE_INPUT, phone)
        self.send_keys(self.EMAIL_INPUT, email)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.send_keys(self.CONFIRM_PASSWORD_INPUT, cnfpassword)
        self.click(self.TERMS_OF_SERVICE)
        self.click(self.REGISTER_BUTTON)


