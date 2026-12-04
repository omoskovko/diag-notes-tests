from pages.base_page import BasePage


class PostPage(BasePage):
    def __init__(self, page, slug: str = "") -> None:
        super().__init__(page)
        self.path = f"/posts/{slug}"
