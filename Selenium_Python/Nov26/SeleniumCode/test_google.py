
import allure
from selenium import webdriver


@allure.title("Verify Google Homepage")
@allure.description("Verify Google homepage title using Selenium.")
@allure.severity(allure.severity_level.CRITICAL)
def test_google_homepage():

    driver = webdriver.Chrome()

    try:
        with allure.step("Open Google website"):
            driver.get("https://www.google.com")

        with allure.step("Verify Google page title"):
            assert "Google" in driver.title

    finally:
        driver.quit()
