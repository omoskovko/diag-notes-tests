import pytest
from playwright.sync_api import expect

from pages import AboutPage

pytestmark = pytest.mark.regression


def test_contact_links(about_page: AboutPage) -> None:
    about_page.open()

    expect(about_page.github_link).to_have_attribute("href", "https://github.com/omoskovko")
    expect(about_page.linkedin_link).to_have_attribute(
        "href", "https://www.linkedin.com/in/oleksandr-moskovko"
    )
