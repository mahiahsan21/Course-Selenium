import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_url(self, url):
        self.driver.get(url)

    def click(self, locator):
        elem = self.wait.until(EC.element_to_be_clickable(locator))
        elem.click()
        return elem

    def type_text(self, locator, text, clear=True):
        elem = self.wait.until(EC.visibility_of_element_located(locator))
        if clear:
            elem.clear()
        elem.send_keys(text)
        return elem

    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def is_visible(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    def verify_toast_message(self, expected_substring=""):
        """Captures success/error toast notifications (top-right alert boxes in Robo2)."""
        toast_locator = (By.XPATH, "//*[contains(@class,'toast') or contains(@class,'alert') or contains(@role,'alert')]")
        msg = self.get_text(toast_locator)
        if expected_substring:
            assert expected_substring.lower() in msg.lower(), f"Expected '{expected_substring}' in toast, got '{msg}'"
        return msg

    def search_table(self, query):
        """Uses the standard 'Type and press enter' data-table search input."""
        search_box = (By.XPATH, "//input[contains(@placeholder,'Type and press enter') or contains(@placeholder,'Search')]")
        elem = self.type_text(search_box, query)
        elem.send_keys(Keys.ENTER)
        time.sleep(1)

    def select_table_row_by_text(self, text):
        """Clicks a table row matching the given text to reveal top action buttons."""
        row = (By.XPATH, f"//table//tr[contains(., '{text}')]")
        self.click(row)

    def confirm_modal_yes(self):
        """Clicks 'YES, DELETE!' / 'RESTORE' / 'YES' on SweetAlert/confirmation popups."""
        yes_btn = (By.XPATH, "//button[contains(translate(., 'abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'), 'YES') or contains(translate(., 'abcdefghijklmnopqrstuvwxyz', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'), 'RESTORE')]")
        self.click(yes_btn)