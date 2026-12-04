from pages.base_page import BasePage


class HomePage(BasePage):
    path = "/"

    def open_first_post(self) -> str:
        """Click the first article on the page and return its title."""
        link = self.post_links().first
        title = link.get_by_role("heading").inner_text().strip()
        link.click()
        return title
