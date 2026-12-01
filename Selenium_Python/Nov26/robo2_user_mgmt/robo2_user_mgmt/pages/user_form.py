from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage


class UserForm(BasePage):
    """Add / Edit user form (dialog or side panel). Labels must match the UI."""
    SAVE = (By.XPATH, "//button[normalize-space()='Save' or normalize-space()='Submit' or "
                      "normalize-space()='Create' or normalize-space()='Update']")
    CANCEL = (By.XPATH, "//button[normalize-space()='Cancel' or normalize-space()='Close']")
    FIELD_ERROR = (By.XPATH, "//*[contains(@class,'error') or contains(@class,'invalid') or "
                             "contains(@class,'mat-error') or contains(@class,'help-block')]")

    @staticmethod
    def field(label):
        return (By.XPATH, f"//label[normalize-space(translate(.,'*:',''))='{label}']/following::input[1]")

    def fill(self, data):
        for label, value in data.items():
            self.type(self.field(label), value)
        return self

    def select_option(self, label, option_text):
        """For dropdowns such as Department / Branch / Role."""
        self.click(self.field(label))
        self.click((By.XPATH, f"//*[(@role='option' or self::li or self::mat-option)]"
                              f"[normalize-space()='{option_text}']"))

    def save(self):
        self.click(self.SAVE)

    def cancel(self):
        self.click(self.CANCEL)
        self.wait_closed()

    def is_open(self, timeout=2):
        return self.exists(self.SAVE, timeout)

    def wait_closed(self):
        self.wait.until(EC.invisibility_of_element_located(self.SAVE))

    def errors(self):
        return [e.text.strip() for e in self.find_all(self.FIELD_ERROR)
                if e.is_displayed() and e.text.strip()]
