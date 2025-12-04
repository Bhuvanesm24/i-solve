from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.firefox.service import Service as FirefoxService
import os

BASE_URL = "https://retailnetbanking.icici.bank.in/login-page"


# ----------------------------
# BROWSER SELECTION
# ----------------------------
def get_browser(browser_name="chrome"):
    browser_name = browser_name.lower()

    if browser_name == "chrome":
        return webdriver.Chrome(service=ChromeService())

    elif browser_name == "edge":
        return webdriver.Edge(service=EdgeService())

    elif browser_name == "firefox":
        return webdriver.Firefox(service=FirefoxService())

    else:
        raise Exception(f"Unsupported browser: {browser_name}")


# ----------------------------
# HOOKS
# ----------------------------
def before_all(context):
    # Read browser from command line or default: chrome
    context.browser_name = context.config.userdata.get("browser", "chrome")

    # Create main driver
    context.browser = get_browser(context.browser_name)

    # ALIAS for compatibility with step files
    context.driver = context.browser            # <<< IMPORTANT FIX

    context.driver.maximize_window()

    # Create screenshot folder
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")


def before_scenario(context, scenario):
    context.driver.delete_all_cookies()
    context.driver.get(BASE_URL)    # URL already common for all tests


def after_scenario(context, scenario):
    # Capture screenshot only if scenario fails
    if scenario.status == "failed":
        screenshot_path = f"screenshots/{scenario.name}.png"
        context.driver.save_screenshot(screenshot_path)


def after_all(context):
    context.driver.quit()
