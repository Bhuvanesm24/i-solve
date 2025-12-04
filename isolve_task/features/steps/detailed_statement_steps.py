from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
def wait_and_find(context, by, value, timeout=10):
    return WebDriverWait(context.driver, timeout).until(
        EC.presence_of_element_located((by, value)))

@when("the user opens the Detailed Statement section")
def step_open_detailed_statement(context):
    wait_and_find(context, By.XPATH, "//span[text()=' DETAILED STATEMENT ']").click()
@when("the user clicks Send Over e-mail")
def step_click_send_email(context):
    wait_and_find(context, By.XPATH, "//button[text()=' Send Over e-mail ']").click()
    time.sleep(2)   # small wait for page load
@when("the user submits the Detailed Statement request")
def step_submit_detailed_statement(context):
    wait_and_find(context,By.XPATH, "//input[@id='ESM_INITIATE.ESM_CYBERRECEIPT.SUBMIT_TO_HOST.PROCESS_FORM_EVENT']").click()
@then("the service request number should be captured and screenshot saved")
def step_capture_service_request(context):
    msg = wait_and_find(context, By.XPATH, "//div[@class='greenbg_new']")
    message_text = msg.text
    print("\n=== SERVICE REQUEST MESSAGE ===")
    print(message_text)
    import re
    numbers = re.findall(r"\d+", message_text)
    if numbers:
        print("Service Request Number:", numbers[0])
    else:
        print("Service Request Number NOT found")
    context.driver.save_screenshot("screenshots/detailed_statement_service_request.png")