
import uuid
import pytest
import allure

from SeleniumCode.pages.add_user_page import AddUserPage


@pytest.fixture
def user_data():

    unique_id = uuid.uuid4().hex[:8]

    return {
        "first_name": "Selenium",
        "last_name": "Tester",
        "username": f"selenium_{unique_id}",
        "email": f"selenium_{unique_id}@example.com",
        "password": "TestPassword@123",
        "confirm_password": "TestPassword@123"
    }


@pytest.fixture
def add_user_page(logged_in_driver):

    page = AddUserPage(logged_in_driver)

    # Navigate to Users and open Add New User here.
    # Use your verified navigation locators.

    return page


@allure.feature("User Management")
@allure.story("User Creation")
@allure.title("COR-TC003-03 - Create user with valid data")
def test_create_user(add_user_page, user_data):

    add_user_page.fill_user_form(user_data)

    add_user_page.click_add_user()

    # TODO: Verify the actual success message
    # or pending Maker-Checker request.
