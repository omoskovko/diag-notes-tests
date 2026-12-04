import pytest
from playwright.sync_api import expect

from pages import CategoriesPage

pytestmark = pytest.mark.regression


def test_all_filter_shows_every_post(categories_page: CategoriesPage) -> None:
    categories_page.open()
    expect(categories_page.filter_buttons.first).to_be_visible()

    all_filter = next(f for f in categories_page.filters() if f.name == "All")

    expect(categories_page.post_titles).to_have_count(all_filter.count)


def test_each_category_filter_shows_declared_number_of_posts(
    categories_page: CategoriesPage,
) -> None:
    """Data-driven from the page itself: works however the categories change."""
    categories_page.open()
    expect(categories_page.filter_buttons.first).to_be_visible()
    filters = [f for f in categories_page.filters() if f.name != "All"]
    assert filters, "No category filters found"

    for category in filters:
        categories_page.select(category.name)
        expect(
            categories_page.post_titles, f"Posts shown for category {category.name!r}"
        ).to_have_count(category.count)
