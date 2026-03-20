# pages/date_picker_page.py

from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from datetime import datetime
import time


class DatePickerPage(BasePage):
    """
    Page Object for the Test Automation Practice blogspot page.
    This version does NOT use iframe switching.
    """
    # --- Locators for Date Picker 1 (Arrows) ---
    DATE_PICKER_1_INPUT = (By.ID, "datepicker")
    CALENDAR_WIDGET_1 = (By.ID, "ui-datepicker-div")
    CALENDAR_MONTH_TEXT_1 = (By.CLASS_NAME, "ui-datepicker-month")
    CALENDAR_YEAR_TEXT_1 = (By.CLASS_NAME, "ui-datepicker-year")
    PREV_MONTH_BUTTON_1 = (By.XPATH, "//a[@data-handler='prev']")
    NEXT_MONTH_BUTTON_1 = (By.XPATH, "//a[@data-handler='next']")

    # --- Locators for Date Picker 2 (Dropdowns) ---
    DATE_PICKER_2_INPUT = (By.ID, "txtDate")
    CALENDAR_MONTH_DROPDOWN_2 = (By.CSS_SELECTOR, "select.ui-datepicker-month")
    CALENDAR_YEAR_DROPDOWN_2 = (By.CSS_SELECTOR, "select.ui-datepicker-year")

    # --- Locators for Date Picker 3 (Date Range) ---
    START_DATE_INPUT = (By.ID, "start-date")
    END_DATE_INPUT = (By.ID, "end-date")
    SUBMIT_BUTTON = (By.CLASS_NAME, "submit-btn")
    RESULT_TEXT = (By.ID, "result")

    # Generic locator for the day number
    CALENDAR_DAY_LINK = (By.XPATH, "//td[@data-handler='selectDay']/a[text()='{}']")

    def __init__(self, driver):
        super().__init__(driver)

    def select_date_with_arrows(self, target_date_str):
        """Selects a date from the calendar that uses navigation arrows."""
        self.logger.info(f"Attempting to select date using arrows: {target_date_str}")
        target_date = datetime.strptime(target_date_str, "%d-%B-%Y")

        self.scroll_to_element(self.DATE_PICKER_1_INPUT)
        self.click(self.DATE_PICKER_1_INPUT)
        self.wait_for_element(self.CALENDAR_WIDGET_1)

        while True:
            month = self.get_text(self.CALENDAR_MONTH_TEXT_1)
            year = self.get_text(self.CALENDAR_YEAR_TEXT_1)
            current_date = datetime.strptime(f"{month} {year}", "%B %Y")

            if current_date.year == target_date.year and current_date.month == target_date.month:
                break
            elif target_date > current_date:
                self.click(self.NEXT_MONTH_BUTTON_1)
            else:
                self.click(self.PREV_MONTH_BUTTON_1)
            time.sleep(0.2)

        day_locator = (self.CALENDAR_DAY_LINK[0], self.CALENDAR_DAY_LINK[1].format(target_date.day))
        self.click(day_locator)

    def select_date_with_dropdowns(self, target_date_str):
        """Selects a date from the calendar that uses dropdowns."""
        self.logger.info(f"Attempting to select date using dropdowns: {target_date_str}")
        target_date = datetime.strptime(target_date_str, "%d-%B-%Y")

        self.scroll_to_element(self.DATE_PICKER_2_INPUT)
        time.sleep(2)
        self.click(self.DATE_PICKER_2_INPUT)
        time.sleep(2)
        self.wait_for_element(self.CALENDAR_WIDGET_1)
        time.sleep(2)

        Select(self.wait_for_element(self.CALENDAR_YEAR_DROPDOWN_2)).select_by_visible_text(str(target_date.year))
        time.sleep(2)
        Select(self.wait_for_element(self.CALENDAR_MONTH_DROPDOWN_2)).select_by_visible_text(target_date.strftime("%b"))
        time.sleep(2)
        day_locator = (self.CALENDAR_DAY_LINK[0], self.CALENDAR_DAY_LINK[1].format(target_date.day))
        self.click(day_locator)

    def select_date_range(self, start_date_str, end_date_str):
        """
        Selects a date range from the native HTML5 date picker using JavaScript
        to ensure reliable date setting.

        Args:
            start_date_str (str): The start date in "YYYY-MM-DD" format.
            end_date_str (str): The end date in "YYYY-MM-DD" format.
        """
        self.logger.info(f"Attempting to select date range: {start_date_str} to {end_date_str}")
        self.scroll_to_element(self.START_DATE_INPUT)

        # --- NEW: Use JavaScript to set the date values directly ---
        start_date_element = self.wait_for_element(self.START_DATE_INPUT)
        self.driver.execute_script("arguments[0].value = arguments[1];", start_date_element, start_date_str)
        self.logger.info(f"Set start date to {start_date_str} using JavaScript.")
        time.sleep(2)

        end_date_element = self.wait_for_element(self.END_DATE_INPUT)
        self.driver.execute_script("arguments[0].value = arguments[1];", end_date_element, end_date_str)
        self.logger.info(f"Set end date to {end_date_str} using JavaScript.")
        time.sleep(2)


        self.click(self.SUBMIT_BUTTON)
        self.logger.info("Date range submitted successfully.")

    def get_date_range_result(self):
        """Returns the text displayed after submitting the date range."""
        return self.get_text(self.RESULT_TEXT)

    def get_selected_date(self, picker_number=1):
        """Gets the currently selected date from the specified input field."""
        locator = self.DATE_PICKER_1_INPUT if picker_number == 1 else self.DATE_PICKER_2_INPUT
        element = self.wait_for_element(locator)
        return element.get_attribute("value") if element else ""