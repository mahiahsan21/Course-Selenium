from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class AddUserPage:

    # ======================================
    # LOCATORS
    # Replace these with actual HTML locators
    # from SelectorsHub.
    # ======================================

    FIRST_NAME = (By.NAME, "first_name")
    LAST_NAME = (By.NAME, "last_name")
    USERNAME = (By.NAME, "username")
    EMAIL = (By.NAME, "email")

    ADDRESS = (By.NAME, "address")
    PHONE = (By.NAME, "phone")
    POSITION = (By.NAME, "position")

    EXPIRY_DATE = (By.NAME, "expiry_date")

    STATUS = (By.NAME, "status")
    ROLE = (By.NAME, "role")
    GROUP = (By.NAME, "group")
    DEPARTMENT = (By.NAME, "department")
    BRANCH = (By.NAME, "branch")

    PASSWORD = (By.NAME, "password")
    CONFIRM_PASSWORD = (By.NAME, "confirm_password")

    COMMENT = (By.NAME, "comment")

    ADD_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Add User']"
    )

    CANCEL_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Cancel']"
    )

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # ======================================
    # FIELD OPERATIONS
    # ======================================

    def enter_text(self, locator, value):

        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        element.clear()
        element.send_keys(value)

    def select_dropdown(self, locator, value):

        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        Select(element).select_by_visible_text(value)

    # ======================================
    # FILL USER FORM
    # ======================================

    def fill_user_form(self, data):

        self.enter_text(
            self.FIRST_NAME, data["first_name"]
        )

        self.enter_text(
            self.LAST_NAME, data["last_name"]
        )

        self.enter_text(
            self.USERNAME, data["username"]
        )

        self.enter_text(
            self.EMAIL, data["email"]
        )

        self.enter_text(
            self.PASSWORD, data["password"]
        )

        self.enter_text(
            self.CONFIRM_PASSWORD,
            data["confirm_password"]
        )

    # ======================================
    # SUBMIT
    # ======================================

    def click_add_user(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.ADD_BUTTON
            )
        ).click()

    def click_cancel(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.CANCEL_BUTTON
            )
        ).click()

    # ======================================
    # VALIDATION
    # ======================================

    def get_validation_messages(self):

        elements = self.driver.find_elements(
            By.XPATH,
            "//*[contains(@class,'error') or "
            "contains(@class,'invalid-feedback')]"
        )

        return [
            element.text.strip()
            for element in elements
            if element.is_displayed() and element.text.strip()
        ]
