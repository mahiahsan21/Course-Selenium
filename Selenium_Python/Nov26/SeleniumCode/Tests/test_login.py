import pytest
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By

from SeleniumCode.Pages.login_page import LoginPage
from SeleniumCode.utilities.config import (
    BASE_URL,
    USERNAME,
    PASSWORD
)


@allure.feature("Authentication")
@allure.title("Verify valid user login")
def test_valid_login():

    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        driver.get(BASE_URL)

        login_page = LoginPage(driver)

        login_page.login(USERNAME, PASSWORD)

        # Wait for the page to respond
        import time
        time.sleep(5)

        print("Current URL:", driver.current_url)
        print("Page Title:", driver.title)

        # Capture login page errors
        print("Page Text:", driver.find_element(
            By.TAG_NAME, "body"
        ).text[:2000])

        driver.save_screenshot("login_debug.png")

        assert "login" not in driver.current_url.lower()

    finally:
        driver.quit()
