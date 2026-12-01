import os
import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from SeleniumCode.utilities.config import BASE_URL, USERNAME, PASSWORD, DOWNLOAD_DIR
from SeleniumCode.Pages.login_page import LoginPage


@pytest.fixture(scope="function")
def driver(request):
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)
    chrome_options = Options()
    prefs = {
        "download.default_directory": DOWNLOAD_DIR,
        "download.prompt_for_download": False,
        "safebrowsing.enabled": True,
    }
    chrome_options.add_experimental_option("prefs", prefs)

    drv = webdriver.Chrome(options=chrome_options)
    drv.maximize_window()
    yield drv

    # Attach screenshot on failure
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        allure.attach(
            drv.get_screenshot_as_png(),
            name=f"failure_{request.node.name}",
            attachment_type=allure.attachment_type.PNG,
        )
    drv.quit()


@pytest.fixture(scope="function")
def logged_in_driver(driver):
    login_page = LoginPage(driver)
    login_page.open_url(BASE_URL)
    login_page.login(USERNAME, PASSWORD)
    return driver


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)