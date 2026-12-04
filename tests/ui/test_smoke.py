"""Smoke: every key page loads, renders its header/footer and has no JS errors."""

import re

import pytest
from playwright.sync_api import Page, expect

from pages import BasePage
from tests.test_data import STATIC_PAGES

pytestmark = pytest.mark.smoke


@pytest.mark.parametrize(("path", "title"), STATIC_PAGES, ids=[p for p, _ in STATIC_PAGES])
def test_page_loads(page: Page, page_errors: list[str], path: str, title: str) -> None:
    base = BasePage(page)

    response = page.goto(path)

    assert response is not None
    assert response.ok, f"{path} returned HTTP {response.status}"
    expect(page).to_have_title(re.compile(re.escape(title)))
    expect(base.header.logo).to_be_visible()
    expect(base.heading).to_be_visible()
    expect(base.footer.root).to_be_visible()
    assert page_errors == [], f"Uncaught JS errors on {path}: {page_errors}"


def test_unknown_page_returns_404(page: Page) -> None:
    base = BasePage(page)

    response = page.goto("/this-page-does-not-exist")

    assert response is not None
    assert response.status == 404
    expect(base.heading).to_have_text("404")
