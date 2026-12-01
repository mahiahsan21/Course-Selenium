import pytest
from selenium.webdriver.common.by import By
from SeleniumCode.utilities import config
from conftest import make_driver
from pages.login_page import LoginPage
from pages.base_page import BasePage


@pytest.mark.smoke
@pytest.mark.regression
def test_tc_nav_01_user_management_menu_has_all_items(users_page):
    for name in ["Users", "Groups", "Roles", "Departments", "Branches"]:
        assert users_page.exists((By.XPATH, f"(//*[normalize-space(text())='{name}'])[1]"), 3), name


@pytest.mark.regression
@pytest.mark.parametrize("name", ["Users", "Groups", "Roles", "Departments", "Branches"])
def test_tc_nav_02_each_submenu_opens(users_page, name):
    users_page.open_submenu(name)
    # sidebar label + page heading => at least two visible elements with this text
    visible = [e for e in users_page.driver.find_elements(
        By.XPATH, f"//*[normalize-space(text())='{name}']") if e.is_displayed()]
    assert len(visible) >= 2, f"'{name}' page did not render a heading"


@pytest.mark.regression
def test_tc_auth_01_wrong_password_is_rejected(driver):
    assert LoginPage(driver).open().login_expect_failure(config.USERNAME or "admin", "definitely-wrong-pass")


@pytest.mark.regression
@pytest.mark.skipif(not config.USERS_URL, reason="needs ROBO2_USERS_URL")
def test_tc_auth_02_users_page_requires_login(request):
    drv = make_driver(request.config.getoption("--headless"))
    try:
        drv.get(config.USERS_URL)                       # no login
        assert BasePage(drv).exists(LoginPage.PASSWORD, 8), "Users page opened without authentication"
    finally:
        drv.quit()
