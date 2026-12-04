"""Cookie consent banner. Consent is persisted in localStorage."""

import json

from playwright.sync_api import Locator, Page

CONSENT_STORAGE_KEY = "diagnotes_consent"


class CookieBanner:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.root: Locator = page.get_by_role("dialog", name="Cookie consent")
        self.accept_button: Locator = self.root.get_by_role("button", name="Accept", exact=True)
        self.decline_button: Locator = self.root.get_by_role("button", name="Decline", exact=True)

    def accept(self) -> None:
        self.accept_button.click()

    def decline(self) -> None:
        self.decline_button.click()

    def stored_consent(self) -> dict | None:
        raw = self.page.evaluate(f"() => localStorage.getItem('{CONSENT_STORAGE_KEY}')")
        return json.loads(raw) if raw else None
