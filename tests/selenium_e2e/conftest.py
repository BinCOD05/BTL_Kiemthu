# -*- coding: utf-8 -*-
import os
import subprocess
import sys
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SUT_DIR = os.path.join(ROOT_DIR, "sut")
EVIDENCE_IMG_DIR = os.path.join(ROOT_DIR, "evidence", "anh")
os.makedirs(EVIDENCE_IMG_DIR, exist_ok=True)


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "bug_evidence(filename): save bug screenshot to evidence/anh/<filename>.png when test fails"
    )


@pytest.fixture(autouse=True)
def reset_sqlite_db():
    """Re-seed deterministic baseline state cleanly via Django ORM before each test."""
    subprocess.run(
        [sys.executable, "seed_demo_data.py"],
        cwd=SUT_DIR,
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    yield


@pytest.fixture(scope="module")
def driver():
    opts = Options()
    opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1440,900")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--lang=en-US")
    drv = webdriver.Chrome(options=opts)
    drv.implicitly_wait(0)
    yield drv
    drv.quit()


@pytest.fixture(autouse=True)
def clear_browser_session(driver):
    driver.delete_all_cookies()
    yield


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed and os.environ.get("CAPTURE_L1_BUGS") == "1":
        drv = item.funcargs.get("driver")
        if drv is not None:
            marker = item.get_closest_marker("bug_evidence")
            if marker and marker.args:
                fname = f"{marker.args[0]}.png"
                drv.save_screenshot(os.path.join(EVIDENCE_IMG_DIR, fname))
