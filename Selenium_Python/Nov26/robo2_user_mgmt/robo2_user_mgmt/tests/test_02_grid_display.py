import time
import pytest
from pages.users_page import UsersPage

EXPECTED_HEADERS = ["Name", "User Name", "Email", "Department", "Branch", "Role"]


@pytest.mark.smoke
@pytest.mark.regression
def test_tc_grid_01_column_headers(users_page):
    headers = users_page.headers()
    for h in EXPECTED_HEADERS:
        assert h in headers, f"Missing column {h}; found {headers}"


@pytest.mark.regression
def test_tc_grid_02_row_count_matches_pager(users_page):
    start, end, total = users_page.pager()
    assert total > 0
    assert len(users_page.rows()) == end - start + 1


@pytest.mark.regression
def test_tc_grid_03_page_size_not_exceeded(users_page):
    assert len(users_page.rows()) <= 100


@pytest.mark.regression
@pytest.mark.parametrize("name", ["ADD", "DELETE", "EXPORT", "IMPORT", "FILTER"])
def test_tc_grid_04_toolbar_icons_visible(users_page, name):
    assert users_page.exists(getattr(UsersPage, name), 3), f"Toolbar icon {name} not found (adjust locator)"


@pytest.mark.regression
def test_tc_grid_05_default_sort_is_name_ascending(users_page):
    names = [n.casefold() for n in users_page.column_values("Name") if n]
    assert names == sorted(names)


@pytest.mark.regression
def test_tc_perf_01_users_page_loads_under_10s(users_page):
    t0 = time.time()
    users_page.open()
    assert time.time() - t0 < 10
