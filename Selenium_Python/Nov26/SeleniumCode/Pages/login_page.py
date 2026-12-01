from selenium.webdriver.common.by import By
from SeleniumCode.utilities.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT = (By.XPATH, "//input[@placeholder='Username/Email' or @name='username']")
    PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Password' or @type='password']")
    LOGIN_BTN = (By.XPATH, "//button[@type='submit' or contains(@class,'login')]")
    REQUEST_SIGNUP_BTN = (By.XPATH, "//a[contains(.,'Request Signup')] | //button[contains(.,'Request Signup')]")
    ERROR_TOAST = (By.XPATH, "//*[contains(@class,'toast') or contains(@class,'error') or contains(@role,'alert')]")

    # Profile & Logout
    USER_PROFILE_MENU = (By.XPATH, "//header//button[last()] | //*[contains(@class,'navbar')]//*[contains(text(),'ADMIN') or contains(@class,'user')]")
    LOGOUT_BTN = (By.XPATH, "//*[contains(text(),'Logout')]")

    # Signup Form (COR-TC042)
    FIRST_NAME = (By.XPATH, "//input[contains(@placeholder,'First Name') or @name='first_name']")
    LAST_NAME = (By.XPATH, "//input[contains(@placeholder,'Last Name') or @name='last_name']")
    SIGNUP_USERNAME = (By.XPATH, "//input[contains(@placeholder,'Username') or @name='username']")
    SIGNUP_EMAIL = (By.XPATH, "//input[contains(@placeholder,'Email') or @name='email']")
    SIGNUP_ADDRESS = (By.XPATH, "//input[contains(@placeholder,'Address') or @name='address']")
    SIGNUP_PHONE = (By.XPATH, "//input[contains(@placeholder,'Phone') or @name='phone']")
    SIGNUP_SUBMIT = (By.XPATH, "//button[contains(.,'SIGN UP') or contains(.,'Signup')]")

    def login(self, username, password):
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BTN)

    def get_login_error(self):
        return self.get_text(self.ERROR_TOAST)

    def submit_signup_request(self, fname, lname, uname, email, phone, address="Dhaka"):
        self.type_text(self.FIRST_NAME, fname)
        self.type_text(self.LAST_NAME, lname)
        self.type_text(self.SIGNUP_USERNAME, uname)
        self.type_text(self.SIGNUP_EMAIL, email)
        self.type_text(self.SIGNUP_ADDRESS, address)
        self.type_text(self.SIGNUP_PHONE, phone)
        self.click(self.SIGNUP_SUBMIT)

    def logout(self):
        self.click(self.USER_PROFILE_MENU)
        self.click(self.LOGOUT_BTN)