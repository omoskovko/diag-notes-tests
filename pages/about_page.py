from playwright.sync_api import Locator, Page

from pages.base_page import BasePage


class AboutPage(BasePage):
    path = "/about"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.github_link: Locator = self.main.get_by_role("link", name="github.com", exact=False)
        self.linkedin_link: Locator = self.main.get_by_role(
            "link", name="linkedin.com", exact=False
        )
