from behave import when, then
from selenium.webdriver.common.by import By
import time
@when("the user clicks on User ID field and then clicks on Password field without entering data")
def step_impl(context):
    driver = context.browser
    time.sleep(1)
    user_field = driver.find_element(By.ID, "user-id")
    user_field.clear()
    user_field.click()
    pwd_field = driver.find_element(By.ID, "password")
    pwd_field.clear()
    time.sleep(0.5)
    pwd_field.click()
@when("the user clicks on Password field and then clicks on User ID field without entering data")
def step_impl(context):
    driver = context.browser
    time.sleep(1)
    pwd_field = driver.find_element(By.ID, "password")
    pwd_field.clear()
    pwd_field.click()
    user_field = driver.find_element(By.ID, "user-id")
    user_field.clear()
    time.sleep(0.5)
    user_field.click()
@then('the inline error message "{expected_error}" should be displayed')
def step_impl(context, expected_error):
    driver = context.browser
    time.sleep(1)
    xpath = f"//*[contains(normalize-space(), '{expected_error}')]"
    error_el = driver.find_element(By.XPATH, xpath)

    assert error_el.is_displayed(), f'Error "{expected_error}" not visible on the page'
