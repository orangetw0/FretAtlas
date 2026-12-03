"""Shared fixtures: open index.html in headless Chromium.

Environment variables (all optional):
  CHROME_PATH  use an installed Chrome/Chromium instead of Playwright's bundled one
  JSPDF_PATH   serve jsPDF from a local file instead of cdnjs (for offline runs)
  OFFLINE=1    answer Google Fonts requests with empty responses (no network needed)
"""
import os
import pathlib

import pytest
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGE_URL = (ROOT / "index.html").as_uri()


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        kw = {"executable_path": os.environ["CHROME_PATH"]} if os.environ.get("CHROME_PATH") else {}
        b = p.chromium.launch(**kw)
        yield b
        b.close()


def _route(page):
    jspdf = os.environ.get("JSPDF_PATH")
    if jspdf:
        page.route("https://cdnjs.cloudflare.com/**",
                   lambda r: r.fulfill(path=jspdf, content_type="application/javascript"))
    if os.environ.get("OFFLINE"):
        page.route("https://fonts.googleapis.com/**", lambda r: r.fulfill(body="", content_type="text/css"))
        page.route("https://fonts.gstatic.com/**", lambda r: r.fulfill(body="", status=404))


def _open(browser, **ctx):
    context = browser.new_context(accept_downloads=True, **ctx)
    page = context.new_page()
    page.errors = []
    page.on("pageerror", lambda e: page.errors.append(str(e)))
    page.on("console", lambda m: page.errors.append(m.text) if m.type == "error" and "fonts" not in m.text else None)
    _route(page)
    page.goto(PAGE_URL)
    page.wait_for_function("window.__fa && window.__fa.SC")
    return context, page


@pytest.fixture
def page(browser):
    context, page = _open(browser, viewport={"width": 1600, "height": 1000})
    yield page
    context.close()


@pytest.fixture
def phone(browser):
    context, page = _open(browser, viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True)
    yield page
    context.close()
