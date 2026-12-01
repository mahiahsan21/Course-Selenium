import time
import allure
from SeleniumCode.utilities.config import BASE_URL
from SeleniumCode.Pages.users_page import UserPage


@allure.feature("Core - User Management")
class TestUserManagement:

    @allure.title("COR-TC003 to COR-TC010: Full User CRUD, Search, Soft Delete, Restore, Perm Delete & Export")
    def test_user_lifecycle(self, logged_in_driver):
        ts = str(int(time.time()))[-6:]
        uname = f"sqa_user_{ts}"
        email = f"sqa_{ts}@robo2mation.dev"
        up = UserPage(logged_in_driver)

        # COR-TC003: User Creation
        up.open_url(f"{BASE_URL}admin/user/")
        up.create_user("SQA", "Intern", uname, email, "TestPass@123")
        up.verify_toast_message()

        # COR-TC005: Search User
        up.search_table(uname)
        assert up.is_visible((up.DELETE_USER_BTN[0], f"//table//td[contains(.,'{uname}')]"))

        # COR-TC004: Update User
        up.edit_user(uname, "SQA_Updated")
        up.verify_toast_message()

        # COR-TC006: Soft Delete User
        up.soft_delete_user(uname)
        up.verify_toast_message()

        # COR-TC009 & COR-TC008: Search & Restore Soft Deleted User
        up.open_url(f"{BASE_URL}admin/user/deleted_user_list")
        up.search_table(uname)
        up.restore_deleted_user(uname)
        up.verify_toast_message()

        # Re-delete to test COR-TC007 (Permanent Delete) & COR-TC010 (Excel Download)
        up.open_url(f"{BASE_URL}admin/user/")
        up.soft_delete_user(uname)
        up.open_url(f"{BASE_URL}admin/user/deleted_user_list")
        up.download_excel()  # COR-TC010
        up.permanent_delete_user(uname)  # COR-TC007
        up.verify_toast_message()