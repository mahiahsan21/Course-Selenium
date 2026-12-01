import pytest

SORTABLE = ["Name", "User Name", "Email", "Department", "Branch", "Role"]


def _order(values):
    vals = [v.casefold() for v in values if v]
    if len(vals) < 2:
        return "n/a"
    if vals == sorted(vals):
        return "asc"
    if vals == sorted(vals, reverse=True):
        return "desc"
    return "unsorted"


@pytest.mark.regression
@pytest.mark.parametrize("header", SORTABLE)
def test_tc_sort_01_column_toggles_asc_desc(users_page, header):
    users_page.sort_by(header)
    first = _order(users_page.column_values(header))
    users_page.sort_by(header)
    second = _order(users_page.column_values(header))
    if "n/a" in (first, second):
        pytest.skip(f"Not enough values in '{header}' to verify sorting")
    # NOTE: server-side collation may differ slightly from Python's casefold sort
    assert {first, second} == {"asc", "desc"}, f"{header}: {first}, {second}"


@pytest.mark.regression
def test_tc_pag_01_next_page_shows_next_range(users_page):
    s1, e1, total = users_page.pager()
    if total <= e1:
        pytest.skip("Only one page of data")
    first_row_before = users_page.table_texts()[0]
    users_page.go_to_page(2)
    s2, _, _ = users_page.pager()
    assert s2 == e1 + 1
    assert users_page.table_texts()[0] != first_row_before


@pytest.mark.regression
def test_tc_pag_02_previous_returns_to_first_page(users_page):
    if users_page.total() <= users_page.pager()[1]:
        pytest.skip("Only one page of data")
    first_row = users_page.table_texts()[0]
    users_page.go_to_page(2)
    users_page.prev_page()
    assert users_page.pager()[0] == 1
    assert users_page.table_texts()[0] == first_row


@pytest.mark.regression
def test_tc_pag_03_last_page_shows_remaining_items(users_page):
    s, e, total = users_page.pager()
    size = e - s + 1
    if total <= size:
        pytest.skip("Only one page of data")
    last_page = -(-total // size)                       # ceiling division
    users_page.go_to_page(last_page)
    s_last, e_last, t = users_page.pager()
    assert e_last == t == total
    assert s_last == (last_page - 1) * size + 1


@pytest.mark.regression
@pytest.mark.parametrize("size", [25, 50])
def test_tc_pag_04_page_size_change(users_page, size):
    users_page.set_page_size(size)
    assert len(users_page.rows()) == min(size, users_page.total())
