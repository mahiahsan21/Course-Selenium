from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    TIMEOUT = 15
    # Loading overlays / spinners (adjust to the UI library Robo2 uses)
    SPINNER = (By.CSS_SELECTOR,
               ".loading, .spinner, .k-loading-mask, [role='progressbar'], "
               ".mat-progress-spinner, .mat-mdc-progress-spinner")
    TOAST = (By.XPATH, "//*[@role='alert' or contains(@class,'toast') or "
                       "contains(@class,'snack') or contains(@class,'notification')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.TIMEOUT)

    def find(self, locator, timeout=None):
        w = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return w.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text, enter=False):
        el = self.find(locator)
        el.clear()
        if el.get_attribute("value"):               # some frameworks ignore clear()
            el.send_keys(Keys.CONTROL, "a", Keys.DELETE)
        el.send_keys(text)
        if enter:
            el.send_keys(Keys.ENTER)

    def exists(self, locator, timeout=2):
        try:
            self.find(locator, timeout)
            return True
        except TimeoutException:
            return False

    def wait_idle(self, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(self.SPINNER))
        except TimeoutException:
            pass

    def toast_text(self, timeout=4):
        try:
            return self.find(self.TOAST, timeout).text
        except TimeoutException:
            return ""
