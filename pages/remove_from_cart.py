import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from pages.base_page import BasePage

class LoginPage(BasePage):
    """
    Page Object for login and product flow on ShoppersStack.
    """

    # --- Element Locators ---
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID,"login-button")
    SELECT_LINK=(By.ID, "item_5_img_link")
    ADD_TO_CART = (By.ID,"add-to-cart")
    CART = (By.XPATH,"//a[@class='shopping_cart_link']")
    VERIFY_PRODUCT = (By.XPATH, "//div[@class='cart_item_label']")
    VERIFY_REMOVED_PRODUCT=(By.XPATH,"//*[@id='remove-sauce-labs-fleece-jacket']")

    def _init_(self, driver):
        super().__init__(driver)
        self.actions = ActionChains(driver)

    def login(self, username, password):
        """
        Performs login using valid credentials.
        """
        self.logger.info(f"Attempting to log in with username: {username}")
        self.send_keys(self.USERNAME_INPUT, username)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    # def add_product_to_the_cart(self):
    #     """
    #     Scrolls to 'Add to Cart', clicks it, then navigates to Cart.
    #     """
    #     self.scroll_into_view(self.ADD_TO_CART)  # Scroll to make sure it's in view
    #     self.click(self.ADD_TO_CART)
    #     self.click(self.CART)

    def hover_and_select_product(self):
        """
        Hover on 'Beauty' tab and click 'Lipstick' sublink.
        """
        self.logger.info("Clicking on Shirt link")
        self.click(self.SELECT_LINK)

    def add_product_to_the_cart(self):
        """
        Clicks on 'Add to Cart' and navigates to Cart icon.
        """
        self.click(self.ADD_TO_CART)
        self.click(self.CART)

    def verify_listed_product(self):
        """
        Verifies if product is present in the cart.
        """
        return self.is_visible(self.VERIFY_PRODUCT)

    def remove_product_from_cart(self):
        self.click(self.VERIFY_REMOVED_PRODUCT)
        time.sleep(2)
        return self