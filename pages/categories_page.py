import re
from dataclasses import dataclass

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage

_FILTER_LABEL = re.compile(r"^\s*(?P<name>.+?)\s*\((?P<count>\d+)\)\s*$", re.DOTALL)


@dataclass(frozen=True)
class CategoryFilter:
    name: str
    count: int


class CategoriesPage(BasePage):
    path = "/categories"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        # Filter buttons are labelled like "Git (1)"; "Toggle menu" lives in the header.
        self.filter_buttons: Locator = self.main.get_by_role("button", name=re.compile(r"\(\d+\)"))
        self.post_titles: Locator = self.main.get_by_role("heading", level=2)

    def filters(self) -> list[CategoryFilter]:
        result = []
        for label in self.filter_buttons.all_inner_texts():
            match = _FILTER_LABEL.match(label)
            if match:
                result.append(CategoryFilter(match["name"], int(match["count"])))
        return result

    def select(self, category: str) -> None:
        self.main.get_by_role(
            "button", name=re.compile(rf"^{re.escape(category)}\s*\(\d+\)$")
        ).click()
