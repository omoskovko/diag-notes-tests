"""Shared fixtures.

Design notes
------------
* ``base_url`` comes from pyproject (``base_url = ...``) and can be overridden with
  ``--base-url`` or ``PYTEST_BASE_URL``, so the same suite runs against any environment.
* Every browser context blocks third-party analytics so test runs never pollute
  production statistics, and pre-seeds cookie consent so the banner does not
  overlap the UI. Mark a test ``@pytest.mark.fresh_visitor`` to see the banner.
* Each test gets a fresh browser context (pytest-playwright default) -> full isolation.
"""

import json
import re
from collections.abc import Generator

import pytest
from playwright.sync_api import (
    APIRequestContext,
    BrowserContext,
    Page,
    Playwright,
    expect,
)

from pages import AboutPage, CategoriesPage, HomePage, SearchPage
from pages.components.cookie_banner import CONSENT_STORAGE_KEY

ANALYTICS_URL = re.compile(r"(google-analytics\.com|googletagmanager\.com|doubleclick\.net)")
DEFAULT_TIMEOUT_MS = 10_000

expect.set_options(timeout=DEFAULT_TIMEOUT_MS)


def prepare_context(context: BrowserContext, *, seed_consent: bool) -> None:
    context.set_default_timeout(DEFAULT_TIMEOUT_MS)
    context.route(ANALYTICS_URL, lambda route: route.abort())
    if seed_consent:
        consent = json.dumps({"analytics": False, "timestamp": 0})
        context.add_init_script(
            f"if (!localStorage.getItem('{CONSENT_STORAGE_KEY}')) "
            f"localStorage.setItem('{CONSENT_STORAGE_KEY}', {json.dumps(consent)});"
        )


# ---------------------------------------------------------------------------
# Browser / context
# ---------------------------------------------------------------------------
@pytest.fixture(autouse=True)
def _configure_context(request: pytest.FixtureRequest) -> None:
    """Apply common context setup to the default ``context`` (only for browser tests)."""
    if "context" not in request.fixturenames:
        return
    context: BrowserContext = request.getfixturevalue("context")
    prepare_context(context, seed_consent=request.node.get_closest_marker("fresh_visitor") is None)


@pytest.fixture
def page_errors(page: Page) -> list[str]:
    """Collect uncaught JavaScript exceptions raised on the page."""
    errors: list[str] = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    return errors


@pytest.fixture
def mobile_page(
    playwright: Playwright, browser, base_url: str, request: pytest.FixtureRequest
) -> Generator[Page]:
    """A page in a mobile viewport (Pixel 7 profile, Chromium)."""
    device = dict(playwright.devices["Pixel 7"])
    device.pop("default_browser_type", None)
    context = browser.new_context(**device, base_url=base_url)
    prepare_context(context, seed_consent=request.node.get_closest_marker("fresh_visitor") is None)
    page = context.new_page()
    yield page
    context.close()


# ---------------------------------------------------------------------------
# API
# ---------------------------------------------------------------------------
@pytest.fixture(scope="session")
def api(playwright: Playwright, base_url: str) -> Generator[APIRequestContext]:
    """HTTP client for checks that do not need a rendered page."""
    context = playwright.request.new_context(base_url=base_url)
    yield context
    context.dispose()


# ---------------------------------------------------------------------------
# Page objects
# ---------------------------------------------------------------------------
@pytest.fixture
def home_page(page: Page) -> HomePage:
    return HomePage(page)


@pytest.fixture
def search_page(page: Page) -> SearchPage:
    return SearchPage(page)


@pytest.fixture
def categories_page(page: Page) -> CategoriesPage:
    return CategoriesPage(page)


@pytest.fixture
def about_page(page: Page) -> AboutPage:
    return AboutPage(page)
