from playwright.sync_api import Locator, Page, Response

from pages.base_page import BasePage


class SearchPage(BasePage):
    path = "/search"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.search_input: Locator = self.main.get_by_role("searchbox")
        self.results: Locator = self.main.locator("a[href^='/posts/']")

    def open_with_query(self, query: str) -> Response | None:
        return self.page.goto(f"{self.path}?q={query}")

    def search(self, query: str) -> None:
        """Search is client-side: results are filtered as the user types."""
        self.search_input.fill(query)

    def no_results_message(self, query: str) -> Locator:
        return self.main.get_by_text(f'No results for "{query}"')
