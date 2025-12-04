from behave import when, then
from selenium.webdriver.common.by import By
import time
@when('the user logs in with username "{username}" and password "{password}"')
def step_impl(context, username, password):
    driver = context.browser
    # small wait to ensure page is ready
    time.sleep(2)
    # Enter username
    user_field = driver.find_element(By.ID, "user-id")
    user_field.clear()
    user_field.send_keys(username)
    # Enter password
    pwd_field = driver.find_element(By.ID, "password")
    pwd_field.clear()
    pwd_field.send_keys(password)
    # Click Login
    driver.find_element(By.XPATH, "//button[text()='Login']").click()
@then('an error popup with message "{expected_error}" should be displayed')
def step_impl(context, expected_error):
    driver = context.browser
    # wait for popup/modal to appear
    time.sleep(2)
    # The error text is inside the main-section div of the modal
    # (based on your screenshot)
    message_element = driver.find_element(By.CSS_SELECTOR, "div.main-section")
    actual_text = message_element.text.strip()
    assert expected_error in actual_text, \
        f"Expected '{expected_error}', but got '{actual_text}'"
@then("the user closes the error popup")
def step_impl(context):
    driver = context.browser
    # Click the "Got it" button in the modal
    time.sleep(1)
    driver.find_element(By.XPATH, "//button[text()='Got it']").click()