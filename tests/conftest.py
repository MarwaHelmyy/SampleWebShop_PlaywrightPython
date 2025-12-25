import shutil
from pathlib import Path

import pytest

from pageObject.Pages import Pages


def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="chrome")


@pytest.fixture
def browserInstance(playwright, request):
    browser_name = request.config.getoption("--browser_name")
    raw_name = request.node.nodeid
    test_name = "".join(c if c.isalnum() or c in ".-" else "_" for c in raw_name).split("_users", 1)[0]
    if browser_name == "chrome":
        browser = playwright.chromium.launch(headless=False)
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)
    videos_dir = Path(rf"C:/Users/mahelmy/PycharmProjects/SampleWebShop/reports/videos/{test_name}")
    context = browser.new_context(viewport=None, record_video_dir=str(videos_dir))
    page = context.new_page()
    page.goto("https://demowebshop.tricentis.com/")
    yield page  # pause
    context.close()
    browser.close()
    failed = getattr(request.node, "_failed_call", False)
    if not failed:
        try:
            if videos_dir.exists():
                shutil.rmtree(videos_dir, ignore_errors=True)
        except Exception:
            pass


# ---------------------------------------------------------------------
@pytest.fixture(autouse=True)
def trace_and_screenshot(browserInstance, request):
    page = browserInstance
    context = page.context
    raw_name = request.node.nodeid.split("_users", 1)[0]
    test_name = "".join(c if c.isalnum() or c in ".-" else "_" for c in raw_name).split("_users", 1)[0]
    base_dir = Path(r"C:/Users/mahelmy/PycharmProjects/SampleWebShop/reports")
    traces_dir = base_dir / "traces"
    screenshots_dir = base_dir / "screenshots"
    traces_dir.mkdir(parents=True, exist_ok=True)
    screenshots_dir.mkdir(parents=True, exist_ok=True)
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    yield
    rep_call = getattr(request.node, "rep_call", None)
    failed = bool(rep_call and rep_call.failed)
    setattr(request.node, "_failed_call", failed)
    if failed:
        try:
            screenshot_path = screenshots_dir / f"{test_name}.png"
            page.screenshot(path=str(screenshot_path), full_page=True)
        except Exception:
            pass
    if failed:
        context.tracing.stop(path=str(traces_dir / f"{test_name}-trace.zip"))
    else:
        context.tracing.stop()


# ---------------------------------------------------------------------

@pytest.fixture
def pages(browserInstance):
    pages_Setup = Pages(browserInstance)
    return pages_Setup

#  python -m pytest --browser_name firefox --tracing on --html=Report.html
# npx playwright test --tracing=retain-on-failure
