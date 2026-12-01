import uuid
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from SeleniumCode.utilities import config
from pages.login_page import LoginPage
from pages.users_page import UsersPage


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run Chrome headless")


def make_driver(headless=False):
    config.DOWNLOAD_DIR.mkdir(exist_ok=True)
    opts = Options()
    if headless:
        opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1920,1080")
    opts.add_experimental_option("prefs", {
        "download.default_directory": str(config.DOWNLOAD_DIR),
        "download.prompt_for_download": False,
    })
    return webdriver.Chrome(options=opts)  # Selenium Manager fetches the driver


@pytest.fixture
def driver(request):
    drv = make_driver(request.config.getoption("--headless"))
    yield drv
    drv.quit()


@pytest.fixture
def users_page(driver):
    assert config.BASE_URL and config.USERNAME and config.PASSWORD, \
        "Set ROBO2_URL, ROBO2_USER and ROBO2_PASS environment variables first"
    LoginPage(driver).open().login(config.USERNAME, config.PASSWORD)
    return UsersPage(driver).open()


@pytest.fixture
def user_data():
    """Unique, clearly-marked test user so cleanup can never touch real data.
    Keys must match the field LABELS shown on your Add User form."""
    s = uuid.uuid4().hex[:8]
    return {
        "Name": f"AutoTest {s}",
        "User Name": f"autotest_{s}",
        "Email": f"autotest_{s}@example.com",
        "Password": "Test@12345",
    }


@pytest.fixture
def created_user(users_page, user_data):
    """Creates a user before the test and deletes it afterwards."""
    users_page.add_user(user_data)
    yield user_data
    try:
        users_page.delete_user(user_data["User Name"])
    except Exception:
        pass  # test may already have deleted it


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed and "driver" in item.funcargs:
        config.SCREENSHOT_DIR.mkdir(exist_ok=True)
        item.funcargs["driver"].save_screenshot(str(config.SCREENSHOT_DIR / f"{item.name}.png"))
