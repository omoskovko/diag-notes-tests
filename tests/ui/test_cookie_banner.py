import pytest
from playwright.sync_api import expect

from pages import HomePage

pytestmark = [pytest.mark.regression, pytest.mark.fresh_visitor]


def test_banner_shown_to_new_visitor(home_page: HomePage) -> None:
    home_page.open()

    expect(home_page.cookie_banner.accept_button).to_be_visible()
    expect(home_page.cookie_banner.decline_button).to_be_visible()


@pytest.mark.parametrize(("action", "analytics"), [("accept", True), ("decline", False)])
def test_consent_choice_is_persisted(home_page: HomePage, action: str, analytics: bool) -> None:
    home_page.open()

    getattr(home_page.cookie_banner, action)()

    expect(home_page.cookie_banner.root).to_be_hidden()
    consent = home_page.cookie_banner.stored_consent()
    assert consent is not None
    assert consent["analytics"] is analytics

    home_page.page.reload()
    expect(home_page.heading).to_be_visible()
    expect(home_page.cookie_banner.root).to_be_hidden()


def test_cookie_settings_can_be_reopened(home_page: HomePage) -> None:
    home_page.open()
    home_page.cookie_banner.decline()
    expect(home_page.cookie_banner.root).to_be_hidden()

    home_page.footer.cookie_settings.click()

    expect(home_page.cookie_banner.root).to_be_visible()
