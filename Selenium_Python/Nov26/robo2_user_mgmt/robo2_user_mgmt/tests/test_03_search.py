import pytest
from SeleniumCode.utilities import config


def _row_blob(row_texts):
    return " | ".join(row_texts).casefold()


@pytest.mark.smoke
@pytest.mark.regression
def test_tc_srch_01_by_username(users_page):
    users_page.search(config.KNOWN_USERNAME)
    rows = users_page.table_texts()
    assert rows, "No rows returned"
    assert all(config.KNOWN_USERNAME.casefold() in _row_blob(r) for r in rows)


@pytest.mark.regression
def test_tc_srch_02_by_email(users_page):
    users_page.search(config.KNOWN_EMAIL)
    assert any(config.KNOWN_EMAIL in r for r in users_page.table_texts())


@pytest.mark.regression
def test_tc_srch_03_case_insensitive(users_page):
    users_page.search(config.KNOWN_USERNAME.upper())
    assert any(config.KNOWN_USERNAME.casefold() in _row_blob(r) for r in users_page.table_texts())


@pytest.mark.regression
def test_tc_srch_04_no_result(users_page):
    users_page.search("zzz_no_such_user_98765")
    assert len(users_page.rows()) == 0 and users_page.total() == 0


@pytest.mark.regression
@pytest.mark.parametrize("payload", ["' OR 1=1 --", "<script>alert(1)</script>", "%%%", "😀"])
def test_tc_srch_05_special_characters_do_not_break_page(users_page, payload):
    users_page.search(payload)
    assert users_page.exists(users_page.SEARCH, 3), "Page crashed / search box vanished"
    assert users_page.driver.find_elements("tag name", "table") or users_page.total() == 0


@pytest.mark.regression
def test_tc_srch_06_clearing_search_restores_full_list(users_page):
    full_total = users_page.total()
    users_page.search(config.KNOWN_USERNAME)
    users_page.clear_search()
    assert users_page.total() == full_total


@pytest.mark.regression
def test_tc_srch_07_leading_trailing_spaces_ignored(users_page):
    users_page.search(f"  {config.KNOWN_USERNAME}  ")
    assert users_page.table_texts(), "Search with surrounding spaces returned nothing"
