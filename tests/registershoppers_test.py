from time import sleep

# tests/test_login.py
import allure
import pytest

from config.environment import Environment
from pages.login_page import LoginPage
from tests.base_test import BaseTest


@allure.feature("Authentication")
@allure.story("User Login")
class TestRegister(BaseTest):
    """
    Test class for login functionality against saucedemo.com.
    # """
    @allure.title("Test successful login with valid credentials")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.sanity
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_successful_register(self):
        """
        Test Case: Verify successful login using credentials from config.yaml.
        """
        # --- Initialize pages and variables ---
        login_page = LoginPage(self.driver)

        env = Environment('register')  # Uses ENV=demo by default if not set
        sleep(2)
        base_url = env.get_base_url()
        sleep(6)

        username = env.get_username()
        sleep(5)
        lastnname = env.get_lastname()
        sleep(5)
        phone = env.get_phone()
        sleep(5)
        email = env.get_email()
        sleep(5)
        cnfpassword=env.get_password()
        sleep(5)
        password = env.get_password()
        sleep(20)


        #
        # with allure.step("Navigate to login page"):
        #     login_page.navigate_to(base_url)
        #     # The is_visible method is inherited from BasePage
        #     assert login_page.is_visible(login_page.USERNAME_INPUT), "Login page did not load properly"
        #
        # with allure.step("Perform login with valid credentials"):
        #     login_page.login(username, password)
        #
        # with allure.step("Verify successful login and page title"):
        #     assert login_page.is_login_successful(), "Login was not successful, inventory page not found."
        #
        #     expected_title = "Swag Labs"  # This is the correct title for saucedemo
        #     actual_title = login_page.get_title()  # This method is inherited from BasePage
        #     assert expected_title == actual_title, f"Expected title '{expected_title}', but got '{actual_title}'"