from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    IMAGE = (By.ID, "ctl00_imglogo")
    SEARCH_BOX = (By.ID, "inputbar")
    SEARCH_BUTTON = (By.ID, "btnTopSearch")
    MY_ACCOUNT = (By.XPATH, "//span[text()='My Account']")
    CART_IMAGE = (By.XPATH, '(//img[@alt="Cart Icon"])[1]')

    NEW_ARRIVALS_MENU = (By.ID, "ctl00_linewrelease")
    BESTSELLER_MENU = (By.CSS_SELECTOR, "#ctl00_libestseller")
    TITLE = (By.CSS_SELECTOR, "#ctl00_phBody_lblHeading")

    def __init__(self, driver):
        super().__init__(driver)

    def click_bestseller(self):
        """Click on bestseller menu and return BestsellerPage object"""
        try:
            self.click(self.BESTSELLER_MENU)
            print("Best seller page opened")
            self.logger.info("Best seller page opened")
            return
        except Exception as e:
            self.logger.error(f"Failed to click bestseller menu: {e}")

    def search_product(self, search_term):
        self.send_keys(self.SEARCH_BOX, search_term)
        self.click(self.SEARCH_BUTTON)
        self.logger.info(f"Searched for product: {search_term}")