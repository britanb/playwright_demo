import pytest
import os
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="function")
def browser(request):
    """Create and yield a browser instance"""
    with sync_playwright() as p:
        headless = not request.config.getoption("--headed")
        browser = p.chromium.launch(headless=headless)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser):
    """Create and yield a page instance"""
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(autouse=True)
def setup_screenshots_dir():
    """Create screenshots directory if it doesn't exist"""
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")
    yield


def pytest_addoption(parser):
    """Add custom command line options"""
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Run tests in headed mode"
    )


@pytest.fixture(scope="function")
def headed_browser(request):
    """Create a browser with headed mode if requested"""
    with sync_playwright() as p:
        headless = not request.config.getoption("--headed")
        browser = p.chromium.launch(headless=headless)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def headed_page(headed_browser):
    """Create a page with headed browser"""
    context = headed_browser.new_context()
    page = context.new_page()
    yield page
    context.close()
