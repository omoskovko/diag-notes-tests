"""Static test data in one place. Update it here when the site's content changes."""

SITE_NAME = "Diag Notes"

# (path, expected <title> fragment) for pages that must always be reachable.
STATIC_PAGES = [
    ("/", "Automotive & Embedded Software Blog"),
    ("/categories", f"Categories — {SITE_NAME}"),
    ("/search", f"Search — {SITE_NAME}"),
    ("/about", "Oleksandr Moskovko"),
    ("/privacy", f"Privacy Policy — {SITE_NAME}"),
    ("/terms", f"Terms of Use — {SITE_NAME}"),
]

MAIN_NAV_LINKS = {
    "Home": "/",
    "Categories": "/categories",
    "About": "/about",
    "Search": "/search",
}

FOOTER_LINKS = {
    "Home": "/",
    "Categories": "/categories",
    "About": "/about",
    "Privacy": "/privacy",
    "Terms": "/terms",
}

# A query that is expected to match at least one article.
SEARCH_QUERY_WITH_RESULTS = "git"
SEARCH_QUERY_WITHOUT_RESULTS = "zzqx-no-such-article"
