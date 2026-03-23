from playwright.sync_api import Page
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Login page object"""

    # Selectors
    USERNAME_INPUT = '#username'
    PASSWORD_INPUT = '#password'
    LOGIN_BUTTON = '#submit'
    ERROR_MESSAGE = '#error'
    SUCCESS_MESSAGE = '.post-content strong'
    LOGOUT_BUTTON = 'a.wp-block-button__link'

    # URL
    LOGIN_PAGE_URL = 'https://practicetestautomation.com/practice-test-login/'

    def __init__(self, page: Page):
        super().__init__(page)

    def navigate_to_login_page(self):
        """Navigate to login page"""
        self.navigate_to(self.LOGIN_PAGE_URL)
        self.wait_for_selector(self.USERNAME_INPUT)

    def enter_username(self, username: str):
        """Enter username"""
        self.fill_input(self.USERNAME_INPUT, username)

    def enter_password(self, password: str):
        """Enter password"""
        self.fill_input(self.PASSWORD_INPUT, password)

    def click_login_button(self):
        """Click login button"""
        self.click(self.LOGIN_BUTTON)
        self.wait_for_load_state("networkidle")

    def get_error_message(self) -> str:
        """Get error message text"""
        self.wait_for_selector(self.ERROR_MESSAGE)
        return self.get_text(self.ERROR_MESSAGE)

    def get_success_message(self) -> str:
        """Get success message text"""
        self.wait_for_selector(self.SUCCESS_MESSAGE)
        return self.get_text(self.SUCCESS_MESSAGE)

    def is_login_button_visible(self) -> bool:
        """Check if login button is visible"""
        return self.is_visible(self.LOGIN_BUTTON)

    def is_error_message_visible(self) -> bool:
        """Check if error message is visible"""
        return self.is_visible(self.ERROR_MESSAGE)

    def is_logout_button_visible(self) -> bool:
        """Check if logout button is visible"""
        return self.is_visible(self.LOGOUT_BUTTON)
