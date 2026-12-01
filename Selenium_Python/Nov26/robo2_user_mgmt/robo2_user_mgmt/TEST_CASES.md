# Robo2 – User Management: Test Case Matrix

Legend: **A** = automated in this project · **M** = manual / needs extra info or a 2nd account · **T** = template, automate after you share the UI details

## 1. Navigation & Access
| ID | Test case | Expected result | Type | Automated in |
|---|---|---|---|---|
| TC-NAV-01 | Open User Management section | Users, Groups, Roles, Departments, Branches listed | A | test_01 |
| TC-NAV-02 | Open each submenu | Matching page/heading loads | A | test_01 |
| TC-NAV-03 | Active submenu is highlighted | Current item visually distinct | M | – |
| TC-NAV-04 | Browser back/forward between submenus | Correct page each time, no errors | M | – |
| TC-NAV-05 | Sidebar collapse/expand (hamburger) | Layout stays usable | M | – |
| TC-AUTH-01 | Login with wrong password | Rejected, stays on login | A | test_01 |
| TC-AUTH-02 | Open Users URL without logging in | Redirected to login | A | test_01 |
| TC-AUTH-03 | Logout then press browser Back | Cannot see user data | M | – |
| TC-AUTH-04 | Session timeout while on Users page | Redirect to login, no data loss/crash | M | – |
| TC-PERM-01 | Login as role without User-Management permission | Menu hidden / access denied | M | – |
| TC-PERM-02 | Read-only role | Add / delete / import icons hidden or disabled | M | – |

## 2. Grid Display
| ID | Test case | Expected result | Type | Automated in |
|---|---|---|---|---|
| TC-GRID-01 | Column headers | Name, User Name, Email, Department, Branch, Role present | A | test_02 |
| TC-GRID-02 | Row count vs pager text | Rows = end − start + 1 | A | test_02 |
| TC-GRID-03 | Default page size | ≤ 100 rows | A | test_02 |
| TC-GRID-04 | Toolbar icons present (add, delete, export, import, filter) | All visible | A | test_02 |
| TC-GRID-05 | Default sort | Name ascending | A | test_02 |
| TC-GRID-06 | Blank Department/Branch cells | Rendered blank, no "null"/"undefined" | M | – |
| TC-GRID-07 | Horizontal scroll to far-right columns | Role / action columns reachable | M | – |
| TC-GRID-08 | Long names/emails | Truncated or wrapped, layout intact | M | – |
| TC-PERF-01 | Users page load time | < 10 s with 1,000+ users | A | test_02 |

## 3. Search
| ID | Test case | Expected result | Type | Automated in |
|---|---|---|---|---|
| TC-SRCH-01 | Search by user name | Only matching rows | A | test_03 |
| TC-SRCH-02 | Search by email | Matching user returned | A | test_03 |
| TC-SRCH-03 | Case-insensitive | Same results for UPPER/lower | A | test_03 |
| TC-SRCH-04 | No matching text | Empty grid / 0 items | A | test_03 |
| TC-SRCH-05 | Special chars, SQL, `<script>`, emoji | No crash, no injection | A | test_03 |
| TC-SRCH-06 | Clear search | Full list restored | A | test_03 |
| TC-SRCH-07 | Leading/trailing spaces | Still finds user | A | test_03 |
| TC-SRCH-08 | Search by partial name / department / role | Partial match works | M | – |
| TC-SRCH-09 | Search, then change page / sort | Search term persists | M | – |

## 4. Filter (advanced filter icon)
| ID | Test case | Expected result | Type |
|---|---|---|---|
| TC-FLT-01 | Open / close filter panel | Panel toggles | T |
| TC-FLT-02 | Filter by Department | Only that department | T |
| TC-FLT-03 | Filter by Branch | Only that branch | T |
| TC-FLT-04 | Filter by Role | Only that role | T |
| TC-FLT-05 | Combine two filters | AND logic applied | T |
| TC-FLT-06 | Filter + search together | Both applied | T |
| TC-FLT-07 | Reset / clear filters | Full list restored | T |

## 5. Sorting
| ID | Test case | Expected result | Type | Automated in |
|---|---|---|---|---|
| TC-SORT-01 | Sort Name asc → desc | Order toggles | A | test_04 |
| TC-SORT-02 | Sort User Name asc → desc | Order toggles | A | test_04 |
| TC-SORT-03 | Sort Email asc → desc | Order toggles | A | test_04 |
| TC-SORT-04 | Sort Department asc → desc | Order toggles | A | test_04 |
| TC-SORT-05 | Sort Branch asc → desc | Order toggles | A | test_04 |
| TC-SORT-06 | Sort Role asc → desc | Order toggles | A | test_04 |
| TC-SORT-07 | Sort applies across all pages (server-side) | Page 2 continues the order | M | – |

## 6. Pagination
| ID | Test case | Expected result | Type | Automated in |
|---|---|---|---|---|
| TC-PAG-01 | Go to page 2 | Range 101–200, different rows | A | test_04 |
| TC-PAG-02 | Previous page | Back on page 1 with same rows | A | test_04 |
| TC-PAG-03 | Last page | Shows remaining items, total matches | A | test_04 |
| TC-PAG-04 | Change page size (25 / 50) | Rows = selected size | A | test_04 |
| TC-PAG-05 | "Previous" disabled on page 1, "Next" disabled on last | Buttons disabled | M | – |
| TC-PAG-06 | Total count (1,012) equals export row count | Counts match | M | – |

## 7. Add User
| ID | Test case | Expected result | Type | Automated in |
|---|---|---|---|---|
| TC-ADD-01 | Create user with valid data | Appears in grid | A | test_05 |
| TC-ADD-02 | Submit empty form | Validation errors, nothing created | A | test_05 |
| TC-ADD-03 | Duplicate user name | Rejected | A | test_05 |
| TC-ADD-04 | Duplicate email | Rejected | A | test_05 |
| TC-ADD-05 | Invalid emails (4 variants) | Rejected | A | test_05 |
| TC-ADD-06 | Cancel add form | No user created | A | test_05 |
| TC-ADD-07 | `<script>` in Name | Not executed, stored safely | A | test_05 |
| TC-ADD-08 | 300-character name | Validation or graceful handling | A | test_05 |
| TC-ADD-09 | Password policy (too short, no digit, no symbol) | Rejected with message | M | – |
| TC-ADD-10 | Assign Department / Branch / Role | Saved and shown in grid | T | – |
| TC-ADD-11 | Leading/trailing spaces in user name | Trimmed or rejected | M | – |
| TC-ADD-12 | New user can log in (and forced password change, if any) | Login works | M | – |
| TC-ADD-13 | Double-click Save | Only one user created | M | – |
| TC-ADD-14 | Unicode / Bangla name | Stored and displayed correctly | M | – |

## 8. Edit User
| ID | Test case | Expected result | Type | Automated in |
|---|---|---|---|---|
| TC-EDT-01 | Edit name | Updated in grid | A | test_06 |
| TC-EDT-02 | Cancel edit | Old value kept | A | test_06 |
| TC-EDT-03 | Edit email to invalid value | Rejected | A | test_06 |
| TC-EDT-04 | Change Department / Branch / Role | Updated | T | – |
| TC-EDT-05 | Edit email to one used by another user | Rejected | M | – |
| TC-EDT-06 | User name field is read-only (if designed so) | Cannot be changed | M | – |
| TC-EDT-07 | Edit own account / change own role | Allowed or blocked per policy | M | – |

## 9. Delete User
| ID | Test case | Expected result | Type | Automated in |
|---|---|---|---|---|
| TC-DEL-01 | Delete single user + confirm | Removed from grid | A | test_06 |
| TC-DEL-02 | Delete + cancel | User kept | A | test_06 |
| TC-DEL-03 | Click delete with nothing selected | No confirmation / message shown | A | test_06 |
| TC-DEL-04 | Bulk delete multiple selected users | All removed | T | – |
| TC-DEL-05 | Delete logged-in admin / last admin | Blocked | M | – |
| TC-DEL-06 | Deleted user cannot log in | Login fails | M | – |
| TC-DEL-07 | Delete user who owns workflows/documents | Defined behaviour (blocked / reassigned) | M | – |

## 10. Import / Export
| ID | Test case | Expected result | Type | Automated in |
|---|---|---|---|---|
| TC-EXP-01 | Export users | File downloads, not empty | A | test_07 |
| TC-EXP-02 | Exported rows equal grid total | Counts match | M | – |
| TC-EXP-03 | Export while search/filter active | Only filtered rows (or documented) | M | – |
| TC-IMP-01 | Import invalid file type | Rejected, count unchanged | A | test_07 |
| TC-IMP-02 | Import valid template | Users created | T | – |
| TC-IMP-03 | Import empty file | Error message | T | – |
| TC-IMP-04 | Import rows with duplicates / missing mandatory fields | Row-level errors reported | T | – |
| TC-IMP-05 | Import very large file (1,000+ rows) | Completes, no timeout | M | – |

## 11. Other User-Management Pages (Groups, Roles, Departments, Branches)
| ID | Test case | Expected result | Type |
|---|---|---|---|
| TC-OTH-01 | Each page loads with grid | Rows + pager visible | A (TC-NAV-02) |
| TC-OTH-02 | Create / edit / delete Department | Same CRUD rules as Users | T |
| TC-OTH-03 | Create / edit / delete Branch | Same CRUD rules | T |
| TC-OTH-04 | Create Role and assign permissions | Role usable by a user | T |
| TC-OTH-05 | Create Group and add users | Members listed | T |
| TC-OTH-06 | Delete Department/Branch/Role in use by users | Blocked or reassigned | M |
