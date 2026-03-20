from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CrmLoginPage(BasePage):

    ##----LOCATORS
    USERNAME_INPUT = (By.XPATH, '//input[@id="txtusername"]')
    PASSWORD_INPUT = (By.XPATH, '//input[@id="txtpassword"]')
    LOGIN_BTN = (By.XPATH, '//button')
    ERROR_MSG = (By.XPATH, '//p[text()="*Invalid username or password"]')
    DASHBOARD_PAGE_HEADER= (By.XPATH, '//div[@class="greeting"]')

    def __init__(self, driver):
        super().__init__(driver)

    def crm_login(self, username, password):
        self.logger.info(f"Attempting to Login with username: {username}")
        self.send_keys(self.USERNAME_INPUT, username)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BTN)

    def is_login_success(self):
        return self.is_visible(self.DASHBOARD_PAGE_HEADER )

    def get_error_msg(self):
        if self.is_visible(self.ERROR_MSG):
            return self.get_text(self.ERROR_MSG)
        return "No error messages found"

