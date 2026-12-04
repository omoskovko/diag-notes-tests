import pytest
from playwright.sync_api import Page, expect

from pages import HomePage

pytestmark = [pytest.mark.regression, pytest.mark.mobile]


def test_desktop_nav_hidden_on_mobile(mobile_page: Page) -> None:
    home = HomePage(mobile_page)
    home.open()

    expect(home.header.nav).to_be_hidden()
    expect(home.header.menu_toggle).to_be_visible()


def test_mobile_menu_navigation(mobile_page: Page, base_url: str) -> None:
    home = HomePage(mobile_page)
    home.open()

    home.header.open_mobile_menu()
    home.header.mobile_menu_link("Categories").click()

    expect(mobile_page).to_have_url(base_url + "/categories")
