# Robo2 User Management – Selenium (Python) tests

## Setup
    python -m venv venv
    venv\Scripts\activate            # Windows   (macOS/Linux: source venv/bin/activate)
    pip install -r requirements.txt

## Configure (PowerShell)
    $env:ROBO2_URL  = "https://<your-robo2-login-url>"
    $env:ROBO2_USER = "<admin username>"
    $env:ROBO2_PASS = "<password>"
    $env:ROBO2_USERS_URL = "https://<direct-url-of-users-page>"   # optional but recommended

bash: `export ROBO2_URL=...` (same names)

## Run
    pytest -m smoke                        # quick check
    pytest -v --html=report.html --self-contained-html
    pytest tests/test_03_search.py -v      # one module
    pytest -m "not destructive"            # read-only tests only

## Fix locators (important)
All locators sit at the top of `pages/*.py`. Open the app, press F12, right-click the element
-> Inspect -> right-click the HTML node -> Copy -> Copy XPath / Copy selector, and paste it in.
Run with a single failing test to iterate quickly, e.g. `pytest -k tc_add_01 -v`.
