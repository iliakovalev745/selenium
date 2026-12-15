import os
import pytest
from utils.driver_factory import create_driver


@pytest.fixture
def driver():
    browser = create_driver()
    yield browser
    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")
        if browser:
            os.makedirs("screenshots", exist_ok=True)
            filename = "".join(
                char if char.isalnum() or char in "-_" else "_"
                for char in item.name
            )
            browser.save_screenshot(os.path.join("screenshots", f"{filename}.png"))
