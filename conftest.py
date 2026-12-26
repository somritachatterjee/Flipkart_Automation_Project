
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pathlib import Path


@pytest.fixture
def driver(request):
    options = Options()
    options.add_argument("--start-maximized")

    browser = webdriver.Chrome(options=options)

    yield browser

    if request.node.rep_call.failed:
        screenshot_dir = Path("reports/screenshots")
        screenshot_dir.mkdir(parents=True, exist_ok=True)

        screenshot_path = screenshot_dir / f"{request.node.name}.png"
        browser.save_screenshot(str(screenshot_path))

        print(f"\nScreenshot saved: {screenshot_path}")

    browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    setattr(item, f"rep_{report.when}", report)