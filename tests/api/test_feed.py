"""RSS feed checks via Playwright's APIRequestContext (no browser page needed)."""

import xml.etree.ElementTree as ET

import pytest
from playwright.sync_api import APIRequestContext

pytestmark = [pytest.mark.api, pytest.mark.regression]


@pytest.fixture(scope="module")
def feed_items(api: APIRequestContext) -> list[ET.Element]:
    response = api.get("/feed.xml")
    assert response.ok, f"/feed.xml returned HTTP {response.status}"
    channel = ET.fromstring(response.body()).find("channel")
    assert channel is not None, "RSS <channel> element is missing"
    return channel.findall("item")


@pytest.mark.smoke
def test_feed_is_valid_rss(api: APIRequestContext) -> None:
    response = api.get("/feed.xml")

    assert response.ok
    assert "xml" in response.headers["content-type"]
    root = ET.fromstring(response.body())
    assert root.tag == "rss"
    assert root.get("version") == "2.0"
    assert root.findtext("channel/title")


def test_feed_items_have_required_fields(feed_items: list[ET.Element]) -> None:
    assert feed_items, "Feed has no items"
    for item in feed_items:
        assert item.findtext("title"), "Item without <title>"
        assert item.findtext("link"), "Item without <link>"


def test_feed_links_are_reachable(api: APIRequestContext, feed_items: list[ET.Element]) -> None:
    broken = []
    for item in feed_items:
        link = item.findtext("link")
        response = api.get(link)
        if not response.ok:
            broken.append(f"{link} -> {response.status}")
    assert not broken, "Broken links in feed:\n" + "\n".join(broken)
