# diag-notes-tests

Automated UI and API tests for [diagnotes.net](https://diagnotes.net), built with
**pytest** and **Playwright**.

## Quick start

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync                               # install dependencies into .venv
uv run playwright install chromium    # download the browser (one time)
uv run pytest                         # run the whole suite
```

### VS Code

Open `diag-notes-tests.code-workspace` (*File → Open Workspace from File…*). It contains
the interpreter, pytest and ruff settings, recommended extensions, debug configurations
(F5) and tasks (*Terminal → Run Task…*).

## Running tests

| Goal                                | Command                                              |
|-------------------------------------|------------------------------------------------------|
| Smoke tests only                    | `uv run pytest -m smoke`                             |
| Everything except mobile            | `uv run pytest -m "not mobile"`                      |
| API tests only (no browser)         | `uv run pytest -m api`                               |
| Parallel run                        | `uv run pytest -n auto`                              |
| Watch the browser                   | `uv run pytest --headed --slowmo 300`                |
| Another browser                     | `uv run pytest --browser firefox`                    |
| Another environment                 | `uv run pytest --base-url https://staging.example`   |
| HTML report                         | `uv run pytest --html=reports/report.html --self-contained-html` |
| Debug a single test (Inspector)     | `PWDEBUG=1 uv run pytest tests/ui/test_search.py -k deep_link` |

When a test fails, its trace, screenshot and video are saved to `test-results/`.
Open a trace with:

```bash
uv run playwright show-trace test-results/<test-name>/trace.zip
```

## Project layout

```
pages/                    Page Object Model
  base_page.py            shared header/footer/cookie banner + open()
  components/             reusable UI components (Header, Footer, CookieBanner)
  home_page.py, search_page.py, categories_page.py, post_page.py, about_page.py
tests/
  conftest.py             fixtures: context setup, mobile page, API client, page objects
  test_data.py            all static test data in one place
  ui/                     browser tests
  api/                    HTTP-level tests (RSS feed)
.github/workflows/        CI: lint + tests on PR/push, report artifacts
pyproject.toml            dependencies, pytest config (base_url, markers, artifacts), ruff
```

## Conventions

- **Page Objects expose locators and actions; tests make the assertions** with
  Playwright's auto-waiting `expect(...)`. No `sleep` / fixed waits.
- **User-facing locators first**: `get_by_role`, `get_by_placeholder`, `get_by_text`.
  CSS is used only where there is no accessible alternative.
- **Isolation**: every test gets a fresh browser context; tests do not depend on order
  and are safe to run in parallel (`-n auto`).
- **Arrange / Act / Assert** structure, one behaviour per test, descriptive names.
- **Data-driven where possible**: e.g. category tests read the expected counts from the
  page itself, so they survive new posts. Fixed data lives in `tests/test_data.py`.
- **Production-safe**: Google Analytics requests are blocked and cookie consent is
  pre-seeded (with analytics off) so test runs never skew site statistics.
  Use `@pytest.mark.fresh_visitor` for tests that need to see the consent banner.
- **Markers**: `smoke`, `regression`, `mobile`, `api`, `fresh_visitor`
  (`--strict-markers` is on, so typos fail fast).
- **Retries only in CI** (`--reruns 1`). Locally, a flaky test should fail loudly.
- Lint/format with `uv run ruff check . && uv run ruff format .`.
