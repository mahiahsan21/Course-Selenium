from selenium.webdriver.common.by import By
from SeleniumCode.utilities import config
from .base_page import BasePage


class LoginPage(BasePage):
    # --- adjust after inspecting the real login page ---
    PASSWORD = (By.CSS_SELECTOR, "input[type='password']")
    USERNAME = (By.XPATH, "//input[@type='password']/preceding::input[1]")
    SUBMIT = (By.XPATH, "//button[@type='submit' or contains(normalize-space(),'Login') "
                        "or contains(normalize-space(),'Log in') or contains(normalize-space(),'Sign in')]")
    LOGGED_IN_MARKER = (By.XPATH, "//input[@placeholder='Search Documents']")

    def open(self):
        self.driver.get(config.BASE_URL)
        return self

    def _submit(self, user, password):
        self.type(self.USERNAME, user)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)

    def login(self, user, password):
        self._submit(user, password)
        self.find(self.LOGGED_IN_MARKER)
        return self

    def login_expect_failure(self, user, password):
        self._submit(user, password)
        return self.exists(self.PASSWORD, 3) and not self.exists(self.LOGGED_IN_MARKER, 3)
