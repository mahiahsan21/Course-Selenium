from selenium.webdriver.common.by import By
from SeleniumCode.utilities.base_page import BasePage


class UserPage(BasePage):
    ADD_USER_ICON = (By.XPATH, "//button[contains(.,'Add User')] | //*[@title='Add User' or @aria-label='Add User']")
    FIRST_NAME = (By.XPATH, "//label[contains(.,'First Name')]/following::input[1]")
    LAST_NAME = (By.XPATH, "//label[contains(.,'Last Name')]/following::input[1]")
    USERNAME = (By.XPATH, "//label[contains(.,'User Name') or contains(.,'Username')]/following::input[1]")
    EMAIL = (By.XPATH, "//label[contains(.,'Email')]/following::input[1]")
    ROLE_DROPDOWN = (By.XPATH, "//label[contains(.,'Role')]/following::*[1]")
    STATUS_DROPDOWN = (By.XPATH, "//label[contains(.,'Status')]/following::*[1]")
    PASSWORD = (By.XPATH, "//label[text()='Password *' or contains(.,'Password')]/following::input[@type='password'][1]")
    CONFIRM_PASSWORD = (By.XPATH, "//label[contains(.,'Confirm Password')]/following::input[@type='password'][1]")
    SUBMIT_ADD_BTN = (By.XPATH, "//button[contains(.,'ADD USER')]")

    # Action toolbar buttons (visible after selecting a row)
    EDIT_USER_BTN = (By.XPATH, "//button[contains(.,'Edit')]")
    UPDATE_USER_BTN = (By.XPATH, "//button[contains(.,'UPDATE USER') or contains(.,'Update')]")
    DELETE_USER_BTN = (By.XPATH, "//button[contains(.,'Delete')]")

    # Soft-Deleted Users Page (/admin/user/deleted_user_list)
    RESTORE_USER_BTN = (By.XPATH, "//button[contains(.,'Restore User')]")
    PERM_DELETE_BTN = (By.XPATH, "//button[contains(.,'Permanently Delete User')]")
    DOWNLOAD_ICON = (By.XPATH, "//button[.//*[local-name()='svg']]//following::*[contains(@class,'download')][1] | //*[@title='Download' or contains(@aria-label,'Download')]")
    EXCEL_OPTION = (By.XPATH, "//*[contains(text(),'Excel')]")

    def create_user(self, fname, lname, uname, email, password, role_name="General User"):
        self.click(self.ADD_USER_ICON)
        self.type_text(self.FIRST_NAME, fname)
        self.type_text(self.LAST_NAME, lname)
        self.type_text(self.USERNAME, uname)
        self.type_text(self.EMAIL, email)
        self.click(self.ROLE_DROPDOWN)
        self.click((By.XPATH, f"//li[contains(.,'{role_name}')] | //div[contains(@class,'option') and contains(.,'{role_name}')]"))
        self.type_text(self.PASSWORD, password)
        self.type_text(self.CONFIRM_PASSWORD, password)
        self.click(self.SUBMIT_ADD_BTN)

    def edit_user(self, search_name, new_first_name):
        self.search_table(search_name)
        self.select_table_row_by_text(search_name)
        self.click(self.EDIT_USER_BTN)
        self.type_text(self.FIRST_NAME, new_first_name)
        self.click(self.UPDATE_USER_BTN)

    def soft_delete_user(self, uname):
        self.search_table(uname)
        self.select_table_row_by_text(uname)
        self.click(self.DELETE_USER_BTN)
        self.confirm_modal_yes()

    def restore_deleted_user(self, uname):
        self.search_table(uname)
        self.select_table_row_by_text(uname)
        self.click(self.RESTORE_USER_BTN)
        self.confirm_modal_yes()

    def permanent_delete_user(self, uname):
        self.search_table(uname)
        self.select_table_row_by_text(uname)
        self.click(self.PERM_DELETE_BTN)
        self.confirm_modal_yes()

    def download_excel(self):
        self.click(self.DOWNLOAD_ICON)
        self.click(self.EXCEL_OPTION)