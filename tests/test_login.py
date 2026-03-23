import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from pages.login_page import LoginPage

# Load feature files
scenarios('../features/login.feature')


@pytest.fixture
def login_page(page):
    """Login page fixture"""
    return LoginPage(page)


# Given Steps
@given("I navigate to the login page")
def navigate_to_login(login_page):
    login_page.navigate_to_login_page()
    assert login_page.is_login_button_visible(), "Login button should be visible"


# When Steps
@when(parsers.parse('I enter username "{username}"'))
def enter_username(login_page, username):
    login_page.enter_username(username)


@when(parsers.parse('I enter password "{password}"'))
def enter_password(login_page, password):
    login_page.enter_password(password)


@when("I click the login button")
def click_login_button(login_page):
    login_page.click_login_button()


@when("I click the login button without entering credentials")
def click_login_button_empty(login_page):
    login_page.click_login_button()


# Then Steps
@then("I should see the dashboard")
def verify_dashboard(login_page):
    login_page.page.wait_for_url("**/logged-in-successfully/**", timeout=10000)
    assert login_page.is_logout_button_visible(), "Should see logout button (dashboard)"


@then(parsers.parse('I should see the success message "{expected_message}"'))
def verify_success_message(login_page, expected_message):
    success_msg = login_page.get_success_message()
    assert expected_message in success_msg, f"Expected '{expected_message}' in '{success_msg}'"


@then("I should see an error message")
def verify_error_message(login_page):
    login_page.page.wait_for_selector(LoginPage.ERROR_MESSAGE, timeout=5000)
    assert login_page.is_error_message_visible(), "Should see error message"


@then("I should remain on the login page")
def verify_login_page(login_page):
    assert login_page.is_login_button_visible(), "Should still be on login page"


@then("I should see a validation error")
def verify_validation_error(login_page):
    login_page.page.wait_for_selector(LoginPage.ERROR_MESSAGE, timeout=10000)
    assert login_page.is_error_message_visible(), "Should see validation error"
