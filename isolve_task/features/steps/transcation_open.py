from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def wait_and_find(context, by, value, timeout=10):
    """Reusable short wait + find."""
    return WebDriverWait(context.driver, timeout).until(
        EC.presence_of_element_located((by, value))
    )


@given("the user is logged in")
def step_user_logged_in(context):
    # Enter username
    wait_and_find(context, By.ID, "user-id").send_keys("Bhuvanes24")
    # Enter password
    wait_and_find(context, By.ID, "password").send_keys("Bhuvan@123")
    # Click login button
    wait_and_find(context, By.XPATH, "//button[text()='Login']").click()
    # Wait until post-login page is loaded (dashboard / account text etc.)
    WebDriverWait(context.driver, 10).until(EC.title_contains("ICICI"))


@when("the user clicks View Statement")
def step_click_view_statement(context):
    wait_and_find(context, By.XPATH, "//p[text()=' View Statement ']").click()


@then("the last 10 transactions should be displayed")
def step_last_10_displayed(context):
    # Using your existing label: "10 transactions"
    tab = wait_and_find(context, By.XPATH, "//p[text()='10 transactions']")
    assert tab.is_displayed(), "Last 10 transactions section is not visible"


@then("a screenshot of the last 10 transactions is captured")
def step_capture_screenshot(context):
    context.driver.save_screenshot(
        "screenshots/last_10_transactions.png"
    )
