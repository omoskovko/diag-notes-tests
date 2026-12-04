import re

import pytest
from playwright.sync_api import expect

from pages import HomePage, PostPage
from tests.test_data import FOOTER_LINKS, MAIN_NAV_LINKS

pytestmark = pytest.mark.regression


@pytest.mark.smoke
@pytest.mark.parametrize(("name", "path"), MAIN_NAV_LINKS.items())
def test_main_nav_link(home_page: HomePage, base_url: str, name: str, path: str) -> None:
    home_page.open()

    home_page.header.go_to(name)

    expect(home_page.page).to_have_url(base_url + path)


@pytest.mark.parametrize(("name", "path"), FOOTER_LINKS.items())
def test_footer_link_target(home_page: HomePage, name: str, path: str) -> None:
    home_page.open()

    expect(home_page.footer.link(name)).to_have_attribute("href", path)


def test_footer_rss_link(home_page: HomePage) -> None:
    home_page.open()

    expect(home_page.footer.rss_link).to_have_attribute("href", "/feed.xml")


def test_logo_leads_home(home_page: HomePage, base_url: str) -> None:
    home_page.page.goto("/about")

    home_page.header.logo.click()

    expect(home_page.page).to_have_url(base_url + "/")


def test_open_post_from_home(home_page: HomePage) -> None:
    home_page.open()
    expect(home_page.post_links().first).to_be_visible()

    title = home_page.open_first_post()

    post = PostPage(home_page.page)
    expect(post.page).to_have_url(re.compile(r"/posts/[\w-]+$"))
    expect(post.heading).to_have_text(title)
    expect(post.page).to_have_title(re.compile(re.escape(title)))
