"""Base class for all page objects.

Page objects expose *locators* and *user actions*. Assertions live in tests
(using Playwright's auto-waiting ``expect``), which keeps page objects reusable.
"""

from playwright.sync_api import Locator, Page, Response

from pages.components import CookieBanner, Footer, Header


class BasePage:
    #: Path relative to ``base_url``. Subclasses override it.
    path: str = "/"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.header = Header(page)
        self.footer = Footer(page)
        self.cookie_banner = CookieBanner(page)
        self.main: Locator = page.get_by_role("main")
        self.heading: Locator = page.get_by_role("heading", level=1)

    def open(self) -> Response | None:
        return self.page.goto(self.path)

    def post_links(self) -> Locator:
        """Links to articles inside <main>, excluding the duplicate "Read →" links."""
        return self.main.locator("a[href^='/posts/']").filter(has_not_text="Read →")
