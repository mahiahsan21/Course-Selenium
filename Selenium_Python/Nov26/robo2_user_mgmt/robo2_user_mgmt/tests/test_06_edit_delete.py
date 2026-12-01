import pytest


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.destructive
def test_tc_edt_01_edit_name(users_page, created_user):
    new_name = "AutoTest Edited"
    users_page.edit_user(created_user["User Name"], {"Name": new_name})
    users_page.search(created_user["User Name"])
    row = users_page.find_row(created_user["User Name"])
    assert new_name in users_page.cell_texts(row)


@pytest.mark.regression
@pytest.mark.destructive
def test_tc_edt_02_cancel_edit_keeps_old_value(users_page, created_user):
    form = users_page.open_edit_form(created_user["User Name"])
    form.fill({"Name": "Should Not Be Saved"})
    form.cancel()
    users_page.search(created_user["User Name"])
    row = users_page.find_row(created_user["User Name"])
    assert created_user["Name"] in users_page.cell_texts(row)


@pytest.mark.regression
@pytest.mark.destructive
def test_tc_edt_03_invalid_email_on_edit_rejected(users_page, created_user):
    form = users_page.open_edit_form(created_user["User Name"])
    form.fill({"Email": "not-an-email"})
    form.save()
    still_open = form.is_open(3)
    if still_open:
        form.cancel()
    assert still_open, "Invalid email accepted on edit"


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.destructive
def test_tc_del_01_delete_user(users_page, user_data):
    users_page.add_user(user_data)
    users_page.delete_user(user_data["User Name"])
    users_page.search(user_data["User Name"])
    assert users_page.find_row(user_data["User Name"]) is None


@pytest.mark.regression
@pytest.mark.destructive
def test_tc_del_02_cancel_delete_keeps_user(users_page, created_user):
    users_page.delete_user(created_user["User Name"], confirm=False)
    users_page.search(created_user["User Name"])
    assert users_page.find_row(created_user["User Name"]) is not None


@pytest.mark.regression
def test_tc_del_03_delete_without_selection_shows_no_confirmation(users_page):
    total = users_page.total()
    users_page.click(users_page.DELETE)
    assert not users_page.exists(users_page.CONFIRM_YES, 2), "Delete confirmation opened with nothing selected"
    assert users_page.total() == total
