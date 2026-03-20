"""
Base Page class containing common, reusable methods for all page objects.
This class is the foundation of the Page Object Model pattern.
"""

import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utils.logger import get_logger  # Import our central logger utility


class BasePage:
    """
    Base class for all page objects. Contains common methods that can be used
    across all page objects to maintain the DRY (Don't Repeat Yourself) principle.
    """

    def __init__(self, driver):
        """
        Initialize BasePage with the WebDriver instance and our central logger.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.logger = get_logger()

    @allure.step("Clicking Element: {locator}")
    def click(self, locator):
        """
        Waits for an element to be clickable and then clicks it.
        Fails the test immediately if the element is not clickable within the timeout.
        """
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
            self.logger.info(f"Successfully clicked element: {locator}")
        except TimeoutException:
            self.logger.error(f"Timeout: Element not clickable: {locator}")
            raise

    @allure.step("Entering text '{text}' into Element: {locator}")
    def send_keys(self, locator, text, clear_first=True):
        """
        Sends keys to an element after waiting for it to be visible.
        Fails the test immediately if the element is not found within the timeout.
        """
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            if clear_first:
                element.clear()
            element.send_keys(text)
            self.logger.info(f"Successfully entered text into element: {locator}")
        except TimeoutException:
            self.logger.error(f"Timeout: Element not visible for text entry: {locator}")
            raise

    @allure.step("Checking if Element is visible: {locator}")
    def is_visible(self, locator, timeout=10):
        """
        Checks if an element is visible on the page within a given timeout.
        Returns True or False. Does not fail the test.
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            self.logger.info(f"Element is visible: {locator}")
            return True
        except TimeoutException:
            self.logger.info(f"Element is not visible within {timeout}s: {locator}")
            return False

    @allure.step("Getting text from Element: {locator}")
    def get_text(self, locator):
        """
        Gets text from an element. Fails test if element not found.
        """
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            text = element.text
            self.logger.info(f"Retrieved text '{text}' from element: {locator}")
            return text
        except TimeoutException:
            self.logger.error(f"Timeout: Could not get text from element as it was not visible: {locator}")
            raise

    @allure.step("Getting page title")
    def get_title(self):
        """Gets the title of the current page."""
        title = self.driver.title
        self.logger.info(f"Current page title: {title}")
        return title

    @allure.step("Navigating to URL: {url}")
    def navigate_to(self, url):
        """Navigates to a specific URL."""
        try:
            self.driver.get(url)
            self.logger.info(f"Successfully navigated to: {url}")
        except Exception as e:
            self.logger.error(f"Failed to navigate to {url}. Error: {e}")
            raise

    @allure.step("Wait for element to be present: {locator}")
    def wait_for_element(self, locator, timeout=20):
        """
        Wait for an element to be present in the DOM.
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            self.logger.info(f"Element found: {locator}")
            return element
        except TimeoutException:
            self.logger.error(f"Timeout: Element was not present within {timeout}s: {locator}")
            raise

    @allure.step("Scroll to element: {locator}")
    def scroll_to_element(self, locator):
        """
        Scrolls to an element on the page to ensure it's in the viewport.
        """
        try:
            element = self.driver.find_element(*locator)
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            self.logger.info(f"Scrolled to element: {locator}")
        except Exception as e:
            self.logger.error(f"Error scrolling to element {locator}: {e}")
            raise


    def get_attribute(self, locator, attribute_name):
        """
        Gets a specific attribute from an element. Fails test if element not found.
        """
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            attribute_value = element.get_attribute(attribute_name)
            self.logger.info(f"Retrieved attribute '{attribute_name}={attribute_value}' from element: {locator}")
            return attribute_value
        except TimeoutException:
            self.logger.error(f"Timeout: Could not get attribute from element as it was not visible: {locator}")
            raise

    @allure.step("Wait for a new window to open and switch to it")
    def wait_for_and_switch_to_new_window(self, main_window_handle, timeout=10):
        """
        Waits for a new window/tab to open and switches the driver's focus to it.
        """
        try:
            self.logger.info("Waiting for new window to open...")
            # Wait for the number of windows to be greater than 1
            self.wait.until(EC.number_of_windows_to_be(2))

            # Find the handle of the new window
            for window_handle in self.driver.window_handles:
                if window_handle != main_window_handle:
                    self.driver.switch_to.window(window_handle)
                    self.logger.info(f"Switched to new window: {window_handle}")
                    return True
            # This part should ideally not be reached if the wait succeeds
            return False
        except TimeoutException:
            self.logger.error(f"Timeout: No new window appeared within {timeout} seconds.")
            raise

    @allure.step("Selecting dropdown by value")
    def select_dropdown_by_value(self, locator, value):
        """
        Selects an option from dropdown using the option's value attribute.
        """
        try:
            dropdown_element = self.driver.find_element(*locator)
            select = Select(dropdown_element)
            select.select_by_value(value)
            self.logger.info(f"Selected dropdown value: {value}")
        except Exception as e:
            self.logger.error(f"Error selecting dropdown by value: {e}")
            raise

    @allure.step("Mouse hovering using ActionChains")
    def hovering_element(self, locator):
        try:
            elements = self.driver.find_elements(*locator)
            actions = ActionChains(self.driver)

            for element in elements:
                actions.move_to_element(element).click().perform()
                print(element.text)

            self.logger.info("Hovering and clicking the elements successfully")

        except Exception as e:
            self.logger.error(f"Error hovering over elements: {e}")
            raise

    @allure.step("Hovering submenu tabs")
    def get_sub_categories(self, locator, category):
        try:
            elements = self.driver.find_elements(*locator)
            actions = ActionChains(self.driver)

            for element in elements:
                actions.move_to_element(element).perform()
                element.click()
                print(f"{element.text}:")

                sub_categories = self.driver.find_elements(*category)
                for item in sub_categories:
                    name = item.text
                    if name:
                        print(name)

            self.logger.info("Successfully hovered and fetched subcategories.")

        except Exception as e:
            self.logger.error(f"Error hovering over elements: {e}")
            raise
