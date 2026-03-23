from playwright.sync_api import sync_playwright, Page


class BasePage:
    """Base page class with common methods for all page objects"""

    def __init__(self, page: Page):
        self.page = page

    def navigate_to(self, url: str):
        """Navigate to a URL"""
        self.page.goto(url, wait_until="networkidle")

    def fill_input(self, selector: str, value: str):
        """Fill an input field"""
        self.page.fill(selector, value)

    def click(self, selector: str):
        """Click an element"""
        self.page.click(selector)

    def get_text(self, selector: str) -> str:
        """Get text content of an element"""
        return self.page.text_content(selector)

    def is_visible(self, selector: str) -> bool:
        """Check if element is visible"""
        return self.page.is_visible(selector)

    def wait_for_selector(self, selector: str, timeout: int = 5000):
        """Wait for element to appear"""
        self.page.wait_for_selector(selector, timeout=timeout)

    def screenshot(self, filename: str):
        """Take a screenshot"""
        self.page.screenshot(path=f"screenshots/{filename}.png")

    def get_page_title(self) -> str:
        """Get page title"""
        return self.page.title()

    def wait_for_load_state(self, state: str = "networkidle"):
        """Wait for page to load"""
        self.page.wait_for_load_state(state)
