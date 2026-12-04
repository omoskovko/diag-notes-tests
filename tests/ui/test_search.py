import pytest
from playwright.sync_api import expect

from pages import SearchPage
from tests.test_data import SEARCH_QUERY_WITH_RESULTS, SEARCH_QUERY_WITHOUT_RESULTS

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_search_finds_matching_posts(search_page: SearchPage) -> None:
    query = SEARCH_QUERY_WITH_RESULTS
    search_page.open()

    search_page.search(query)

    expect(search_page.results.first).to_be_visible()
    for text in search_page.results.all_inner_texts():
        assert query.lower() in text.lower(), f"Result does not match {query!r}: {text[:80]!r}"


def test_search_query_is_reflected_in_url(search_page: SearchPage, base_url: str) -> None:
    search_page.open()

    search_page.search(SEARCH_QUERY_WITH_RESULTS)

    expect(search_page.page).to_have_url(f"{base_url}/search?q={SEARCH_QUERY_WITH_RESULTS}")


def test_search_deep_link_prefills_query(search_page: SearchPage) -> None:
    search_page.open_with_query(SEARCH_QUERY_WITH_RESULTS)

    expect(search_page.search_input).to_have_value(SEARCH_QUERY_WITH_RESULTS)
    expect(search_page.results.first).to_be_visible()


def test_search_without_results(search_page: SearchPage) -> None:
    search_page.open()

    search_page.search(SEARCH_QUERY_WITHOUT_RESULTS)

    expect(search_page.no_results_message(SEARCH_QUERY_WITHOUT_RESULTS)).to_be_visible()
    expect(search_page.results).to_have_count(0)


def test_search_is_case_insensitive(search_page: SearchPage) -> None:
    search_page.open_with_query(SEARCH_QUERY_WITH_RESULTS.lower())
    expect(search_page.results.first).to_be_visible()
    lower_count = search_page.results.count()

    search_page.search(SEARCH_QUERY_WITH_RESULTS.upper())

    expect(search_page.results).to_have_count(lower_count)
