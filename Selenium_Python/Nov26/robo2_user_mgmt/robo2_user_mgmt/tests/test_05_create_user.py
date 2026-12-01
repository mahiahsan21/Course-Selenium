import pytest
from selenium.common.exceptions import NoAlertPresentException


def _cleanup(users_page, username):
    try:
        users_page.delete_user(username)
    except Exception:
        pass


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.destructive
def test_tc_add_01_create_valid_user(users_page, created_user):
    users_page.search(created_user["User Name"])
    row = users_page.find_row(created_user["User Name"])
    assert row is not None, "New user not visible in grid"
    assert created_user["Email"] in users_page.cell_texts(row)


@pytest.mark.regression
def test_tc_add_02_mandatory_fields_validation(users_page):
    total_before = users_page.total()
    form = users_page.open_add_form()
    form.save()                                         # submit empty form
    assert form.is_open(), "Form closed with empty mandatory fields"
    assert form.errors(), "No validation message shown"
    form.cancel()
    assert users_page.total() == total_before


@pytest.mark.regression
@pytest.mark.destructive
def test_tc_add_03_duplicate_username_rejected(users_page, created_user):
    dup = dict(created_user, Email=f"other_{created_user['Email']}")
    form = users_page.open_add_form()
    form.fill(dup)
    form.save()
    rejected = form.is_open(3) or any(w in users_page.toast_text().lower()
                                      for w in ("exist", "already", "duplicate", "taken"))
    if form.is_open(1):
        form.cancel()
    assert rejected, "Duplicate username was accepted"
    users_page.search(created_user["User Name"])
    assert sum(created_user["User Name"] in t for t in users_page.table_texts()) == 1


@pytest.mark.regression
@pytest.mark.destructive
def test_tc_add_04_duplicate_email_rejected(users_page, created_user):
    dup = dict(created_user, **{"User Name": created_user["User Name"] + "x"})
    form = users_page.open_add_form()
    form.fill(dup)
    form.save()
    rejected = form.is_open(3) or any(w in users_page.toast_text().lower()
                                      for w in ("exist", "already", "duplicate", "taken"))
    if form.is_open(1):
        form.cancel()
    else:
        _cleanup(users_page, dup["User Name"])
    assert rejected, "Duplicate email was accepted (remove this test if the product allows it)"


@pytest.mark.regression
@pytest.mark.destructive
@pytest.mark.parametrize("bad_email", ["plainaddress", "@no-local.com", "a@b", "a b@c.com"])
def test_tc_add_05_invalid_email_rejected(users_page, user_data, bad_email):
    user_data["Email"] = bad_email
    form = users_page.open_add_form()
    form.fill(user_data)
    form.save()
    still_open = form.is_open(3)
    if still_open:
        form.cancel()
    else:
        _cleanup(users_page, user_data["User Name"])
    assert still_open, f"Invalid email '{bad_email}' was accepted"


@pytest.mark.regression
def test_tc_add_06_cancel_does_not_create_user(users_page, user_data):
    form = users_page.open_add_form()
    form.fill(user_data)
    form.cancel()
    users_page.search(user_data["User Name"])
    assert users_page.find_row(user_data["User Name"]) is None


@pytest.mark.regression
@pytest.mark.destructive
def test_tc_add_07_xss_in_name_is_not_executed(users_page, user_data):
    user_data["Name"] = "<script>alert('xss')</script>"
    try:
        users_page.add_user(user_data)
        users_page.search(user_data["User Name"])
        try:
            users_page.driver.switch_to.alert
            pytest.fail("XSS payload executed (alert popped)")
        except NoAlertPresentException:
            pass
    finally:
        _cleanup(users_page, user_data["User Name"])


@pytest.mark.regression
@pytest.mark.destructive
def test_tc_add_08_very_long_values_handled(users_page, user_data):
    user_data["Name"] = "A" * 300
    form = users_page.open_add_form()
    form.fill(user_data)
    form.save()
    handled = form.is_open(3) or bool(users_page.toast_text())
    if form.is_open(1):
        form.cancel()
    else:
        _cleanup(users_page, user_data["User Name"])
    assert handled, "No validation/feedback for a 300-character name"
