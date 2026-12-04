"""Site header: logo, desktop navigation and the mobile (hamburger) menu."""

from playwright.sync_api import Locator, Page


class Header:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.root: Locator = page.locator("header")
        self.logo: Locator = self.root.get_by_role("link").filter(
            has=page.get_by_role("img", name="Diag Notes")
        )
        self.nav: Locator = self.root.get_by_role("navigation", name="Main navigation")
        self.menu_toggle: Locator = self.root.get_by_role("button", name="Toggle menu")

    def nav_link(self, name: str) -> Locator:
        """Desktop navigation link (Home / Categories / About / Search)."""
        return self.nav.get_by_role("link", name=name, exact=True)

    def mobile_menu_link(self, name: str) -> Locator:
        """Link inside the expanded mobile menu (rendered outside the desktop <nav>)."""
        return self.root.get_by_role("link", name=name, exact=True).filter(visible=True)

    def go_to(self, name: str) -> None:
        self.nav_link(name).click()

    def open_mobile_menu(self) -> None:
        self.menu_toggle.click()
