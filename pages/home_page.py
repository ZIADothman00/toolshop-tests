"""Page Object for the Toolshop home page."""

from playwright.sync_api import Locator, Page, expect


class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.search_input = page.get_by_test_id("search-query")
        self.search_button = page.get_by_test_id("search-submit")
        self.search_term = page.get_by_test_id("search-term")
        self.search_results = page.get_by_test_id("search_completed")
        self.filtered_results = page.get_by_test_id("filter_completed")
        self.product_names: Locator = page.get_by_test_id("product-name")

    def open(self) -> None:
        self.page.goto("/")
        self.product_names.first.wait_for()

    def search(self, term: str) -> None:
        self.search_input.fill(term)
        self.search_button.click()
        # Wait for the page to report this search as done, so we never read
        # the old product list.
        expect(self.search_term).to_have_text(term)
        self.search_results.wait_for()

    def filter_by_category(self, name: str) -> None:
        self.page.get_by_label(name, exact=True).check()
        self.filtered_results.wait_for()

    def clear_category(self, name: str) -> None:
        self.page.get_by_label(name, exact=True).uncheck()
