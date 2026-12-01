import time
import pytest
from SeleniumCode.utilities import config


def _wait_for_download(timeout=30):
    end = time.time() + timeout
    while time.time() < end:
        files = [f for f in config.DOWNLOAD_DIR.iterdir()
                 if f.is_file() and f.name != ".gitkeep" and not f.name.endswith(".crdownload")]
        if files:
            return files[0]
        time.sleep(0.5)
    return None


@pytest.mark.regression
def test_tc_exp_01_export_downloads_a_file(users_page):
    for f in config.DOWNLOAD_DIR.iterdir():
        if f.is_file() and f.name != ".gitkeep":
            f.unlink()
    users_page.click(users_page.EXPORT)
    downloaded = _wait_for_download()
    assert downloaded is not None, "No file downloaded (check the EXPORT icon locator)"
    assert downloaded.stat().st_size > 0


@pytest.mark.regression
@pytest.mark.destructive
def test_tc_imp_01_invalid_file_type_is_rejected(users_page, tmp_path):
    bad = tmp_path / "not_a_user_file.exe"
    bad.write_text("this is not a valid import file")
    total = users_page.total()
    users_page.click(users_page.IMPORT)
    users_page.driver.find_element(*users_page.FILE_INPUT).send_keys(str(bad))
    users_page.wait_idle()
    users_page.driver.refresh()
    users_page.open()
    assert users_page.total() == total, "User count changed after importing an invalid file"
