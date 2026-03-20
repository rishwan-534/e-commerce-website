# pages/bestseller_page.py

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class BestsellerPage(BasePage):
    """Page object representing the Bestseller page."""

    # A unique element on the Bestseller page, e.g., the page heading
    PAGE_HEADING = (By.CSS_SELECTOR, "#ctl00_phBody_lblHeading")

    def __init__(self, driver):
        super().__init__(driver)

    def get_page_heading(self):
        """Returns the text of the main page heading."""
        return self.get_text(self.PAGE_HEADING)






