from behave import given, when, then
from pages.login_page import LoginPage
import time

@given('the user is on the OrangeHRM login page')
def step_given_user_on_login_page(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.navigate_to_login()
    time.sleep(2) # Give it a bit to load properly

@when('the user enters username "{username}" and password "{password}"')
def step_when_user_enters_credentials(context, username, password):
    context.login_page.enter_username(username)
    context.login_page.enter_password(password)
    context.login_page.click_login()

@then('the user should be redirected to the dashboard')
def step_then_user_redirected_to_dashboard(context):
    assert context.login_page.is_dashboard_displayed(), "Dashboard header was not displayed."

@then('the user should see an error message "{error_message}"')
def step_then_user_sees_error_message(context, error_message):
    actual_message = context.login_page.get_error_message()
    assert actual_message == error_message, f"Expected error '{error_message}', but got '{actual_message}'"
