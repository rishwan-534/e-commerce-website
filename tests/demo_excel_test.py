















# tests/test_login.py
import allure
import pytest

from config.environment import Environment
from pages.demo_excel_login import LoginPage
from tests.base_test import BaseTest
from utils.data_providers import get_filtered_test_data

@allure.feature("Authentication")
@allure.story("User Login")

class TestLogin(BaseTest):
    WORKBOOK="TestData_AppName.xlsx"
    SHEET="Login_credentials"

    @allure.title("Test successful login with valid credentials")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.sanity
    @pytest.mark.smoke
    @pytest.mark.regression

    def test_successful_login(self):
        """
        Test Case: Verify successful login using credentials from config.yaml.
        """
        # --- Initialize pages and variables ---
        login_page = LoginPage(self.driver)
        env = Environment()  # Uses ENV=demo by default if not set
        base_url = env.get_base_url()
        username = env.get_username()
        password = env.get_password()

        with allure.step("Navigate to login page"):
            login_page.navigate_to(base_url)
            # The is_visible method is inherited from BasePage
            assert login_page.is_visible(login_page.USERNAME_INPUT), "Login page did not load properly"

        with allure.step("Perform login with valid credentials"):
            login_page.login(username, password)

        with allure.step("Verify successful login and page title"):
            assert login_page.is_login_successful(), "Login was not successful, inventory page not found."

            expected_title = "Swag Labs"  # This is the correct title for saucedemo
            actual_title = login_page.get_title()  # This method is inherited from BasePage
            assert expected_title == actual_title, f"Expected title '{expected_title}', but got '{actual_title}'"