import re
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait

from SeleniumCode.utilities import config
from .base_page import BasePage
from .user_form import UserForm

PAGER_RE = re.compile(r"([\d,]+)\s*-\s*([\d,]+)\s+of\s+([\d,]+)")


def _num(s):
    return int(s.replace(",", ""))


def icon(*keywords):
    """Locator for icon-only buttons, matched by title / aria-label / tooltip text.
    Replace with exact locators once you inspect the real DOM."""
    attrs = ("title", "aria-label", "mattooltip", "data-testid", "data-tooltip")
    low = "translate(@{a},'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz')"
    cond = " or ".join(f"contains({low.format(a=a)},'{k}')" for a in attrs for k in keywords)
    return (By.XPATH, f"//*[self::button or self::a or self::i or self::span or self::div][{cond}]")


class UsersPage(BasePage):
    # ---------- locators (edit here only) ----------
    SUBTITLE = (By.XPATH, "//*[contains(text(),'Access and manage all user information')]")
    SEARCH = (By.XPATH, "//input[@placeholder='Type and press enter']")
    ROWS = (By.XPATH, "//table//tbody/tr[td] | //*[@role='row'][.//*[@role='gridcell']]")
    HEADERS = (By.XPATH, "//table//thead//th | //*[@role='columnheader']")
    CELLS = (By.XPATH, ".//td | .//*[@role='gridcell']")
    PAGER_INFO = (By.XPATH, "//*[contains(text(),' items')]")

    ADD = icon("add", "new user", "create")
    DELETE = icon("delete", "trash", "remove")
    EXPORT = icon("export", "download")
    IMPORT = icon("import", "upload")
    FILTER = icon("filter")
    NEXT = icon("next", "right")
    PREV = icon("previous", "prev", "left")

    CONFIRM_YES = (By.XPATH, "//button[normalize-space()='Yes' or normalize-space()='OK' or "
                             "normalize-space()='Confirm' or normalize-space()='Delete']")
    CONFIRM_NO = (By.XPATH, "//button[normalize-space()='No' or normalize-space()='Cancel']")
    FILE_INPUT = (By.CSS_SELECTOR, "input[type='file']")

    # ---------- navigation ----------
    def open_submenu(self, name):
        item = (By.XPATH, f"(//*[normalize-space(text())='{name}'])[1]")
        if not self.exists(item, 2):  # sidebar group collapsed -> expand it
            self.click((By.XPATH, "(//*[normalize-space(text())='User Management'])[1]"))
        self.click(item)
        self.wait_idle()

    def open(self):
        if config.USERS_URL:
            self.driver.get(config.USERS_URL)
        else:
            self.open_submenu("Users")
        self.find(self.SUBTITLE)
        self.wait_idle()
        return self

    # ---------- reading the grid ----------
    def rows(self):
        return self.find_all(self.ROWS)

    def cell_texts(self, row):
        return [c.text.strip() for c in row.find_elements(*self.CELLS)]

    def table_texts(self):
        return [self.cell_texts(r) for r in self.rows()]

    def headers(self):
        return [h.text.strip() for h in self.find_all(self.HEADERS) if h.text.strip()]

    def column_values(self, header):
        idx = self.headers().index(header)
        return [t[idx] for t in self.table_texts() if len(t) > idx]

    def pager(self, timeout=3):
        """Returns (start, end, total) from text like '1-100 of 1,012 items'."""
        try:
            text = self.find(self.PAGER_INFO, timeout).text
        except TimeoutException:
            return (0, 0, 0)
        m = PAGER_RE.search(text)
        return tuple(_num(x) for x in m.groups()) if m else (0, 0, 0)

    def total(self):
        return self.pager()[2]

    def find_row(self, username):
        for row in self.rows():
            if username in self.cell_texts(row):
                return row
        return None

    def _wait_pager_change(self, before):
        self.wait_idle()
        try:
            WebDriverWait(self.driver, 4).until(lambda d: self.pager(1) != before)
        except TimeoutException:
            pass

    # ---------- search / sort / paging ----------
    def search(self, text):
        before = self.pager()
        box = self.find(self.SEARCH)
        box.clear()
        if box.get_attribute("value"):
            box.send_keys(Keys.CONTROL, "a", Keys.DELETE)
        box.send_keys(text, Keys.ENTER)
        self._wait_pager_change(before)
        return self

    def clear_search(self):
        return self.search("")

    def sort_by(self, header):
        self.click((By.XPATH, f"//*[(self::th or @role='columnheader')][normalize-space()='{header}']"))
        self.wait_idle()

    def go_to_page(self, n):
        before = self.pager()
        self.click((By.XPATH, f"(//*[self::button or self::a or self::li][normalize-space()='{n}'])[last()]"))
        self._wait_pager_change(before)

    def next_page(self):
        before = self.pager()
        self.click(self.NEXT)
        self._wait_pager_change(before)

    def prev_page(self):
        before = self.pager()
        self.click(self.PREV)
        self._wait_pager_change(before)

    def set_page_size(self, n):
        before = self.pager()
        self.click((By.XPATH, "//*[contains(text(),' items')]/following::*[self::select or self::span "
                              "or self::div or self::button][normalize-space(text())!=''][1]"))
        self.click((By.XPATH, f"//*[(@role='option' or self::li or self::option)][normalize-space()='{n}']"))
        self._wait_pager_change(before)

    # ---------- actions ----------
    def open_add_form(self):
        self.click(self.ADD)
        form = UserForm(self.driver)
        form.find(form.SAVE)
        return form

    def add_user(self, data):
        form = self.open_add_form()
        form.fill(data)
        form.save()
        form.wait_closed()
        self.wait_idle()
        return self

    def select_row(self, row):
        boxes = row.find_elements(By.XPATH, ".//input[@type='checkbox']")
        if boxes:
            self.driver.execute_script("arguments[0].click()", boxes[0])
        else:
            row.click()

    def delete_user(self, username, confirm=True):
        self.search(username)
        row = self.find_row(username)
        assert row, f"User '{username}' not found in grid"
        self.select_row(row)
        self.click(self.DELETE)
        self.click(self.CONFIRM_YES if confirm else self.CONFIRM_NO)
        self.wait_idle()
        return self

    def open_edit_form(self, username):
        self.search(username)
        row = self.find_row(username)
        assert row, f"User '{username}' not found in grid"
        btns = row.find_elements(By.XPATH, ".//*[contains(@title,'Edit') or contains(@aria-label,'Edit')]")
        if btns:
            btns[0].click()
        else:                                   # fall back: double-click the row
            ActionChains(self.driver).double_click(row).perform()
        form = UserForm(self.driver)
        form.find(form.SAVE)
        return form

    def edit_user(self, username, changes):
        form = self.open_edit_form(username)
        form.fill(changes)
        form.save()
        form.wait_closed()
        self.wait_idle()
        return self
