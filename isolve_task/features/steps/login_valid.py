from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time

@given("the user is on the login page")
def step_impl(context):
    time.sleep(2)
    pass
@when("the user enters valid username and password")
def step_impl(context):
    driver = context.browser
    time.sleep(2)
    driver.find_element(By.ID, "user-id").clear()
    driver.find_element(By.ID, "user-id").send_keys("*******")
    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys("*****@123")


@when("the user clicks the Login button")
def step_impl(context):
    time.sleep(1)   # small wait
    context.browser.find_element(By.XPATH, "//button[text()='Login']").click()


@then("the user should be navigated to the home page")
def step_impl(context):
    driver = context.browser
    time.sleep(2)
    actual_title = driver.title
    expected_title = "ICICI Bank- Net Banking"   # <<< change to your real home page title
    assert actual_title == expected_title, \
        f"Expected '{expected_title}', but got '{actual_title}'"
