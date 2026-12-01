import time
import allure
import pytest
from SeleniumCode.utilities.config import BASE_URL, USERNAME, PASSWORD
from SeleniumCode.Pages.login_page import LoginPage


@allure.feature("Core - Authentication")
class TestAuthentication:

    @allure.title("COR-TC001: Valid Login")
    def test_cor_tc001_valid_login(self, driver):
        lp = LoginPage(driver)
        lp.open_url(BASE_URL)
        lp.login(USERNAME, PASSWORD)
        time.sleep(2)
        assert "login" not in driver.current_url.lower()

    @allure.title("COR-TC002: Invalid or Empty Login")
    @pytest.mark.parametrize("user,pwd", [("", ""), ("invalid_user", "wrong_pass")])
    def test_cor_tc002_invalid_login(self, driver, user, pwd):
        lp = LoginPage(driver)
        lp.open_url(BASE_URL)
        lp.login(user, pwd)
        assert "login" in driver.current_url.lower() or lp.is_visible(lp.ERROR_TOAST)

    @allure.title("COR-TC011 & COR-TC012: Lock User after failed attempts & verify lock message")
    def test_cor_tc011_tc012_lock_user(self, driver):
        lp = LoginPage(driver)
        test_lock_user = "qa_lock_test_user"  # Ensure this test user exists before running
        for _ in range(5):
            lp.open_url(BASE_URL)
            lp.login(test_lock_user, "WrongPassword123!")
            time.sleep(1)
        err = lp.get_login_error()
        assert "locked due to unsuccessful login attempts" in err.lower()

    @allure.title("COR-TC013, COR-TC014, COR-TC015: Restricted User Status Login")
    @pytest.mark.parametrize("uname,expected_msg", [
        ("qa_inactive_user", "This account is inactive. Please contact with administrator."),
        ("qa_blocked_user", "This account is blocked. Please contact with administrator."),
        ("qa_closed_user", "This account is closed. Please contact with administrator."),
    ])
    def test_cor_tc013_to_015_restricted_statuses(self, driver, uname, expected_msg):
        lp = LoginPage(driver)
        lp.open_url(BASE_URL)
        lp.login(uname, "ValidPass@123")
        err = lp.get_login_error()
        assert expected_msg.lower() in err.lower()

    @allure.title("COR-TC042: Request Sign-up")
    def test_cor_tc042_request_signup(self, driver):
        ts = int(time.time())
        lp = LoginPage(driver)
        lp.open_url(f"{BASE_URL}login/signup/")
        lp.submit_signup_request("QA", "Intern", f"intern_{ts}", f"intern_{ts}@example.com", "01700000000")
        lp.verify_toast_message()

    @allure.title("COR-TC056: Logout")
    def test_cor_tc056_logout(self, logged_in_driver):
        lp = LoginPage(logged_in_driver)
        lp.logout()
        time.sleep(2)
        assert "login" in logged_in_driver.current_url.lower()