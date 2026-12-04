"""Site footer: secondary navigation, legal links and the cookie settings button."""

from playwright.sync_api import Locator, Page


class Footer:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.root: Locator = page.locator("footer")
        self.nav: Locator = self.root.get_by_role("navigation", name="Footer links")
        self.rss_link: Locator = self.root.get_by_role("link", name="RSS feed")
        self.cookie_settings: Locator = self.root.get_by_role("button", name="Cookies")
        self.copyright: Locator = self.root.get_by_text("Diag Notes", exact=False).last

    def link(self, name: str) -> Locator:
        return self.root.get_by_role("link", name=name, exact=True)
