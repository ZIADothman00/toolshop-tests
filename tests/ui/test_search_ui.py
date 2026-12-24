import re

import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui


def test_search_shows_only_matching_products(home_page):
    home_page.search("hammer")

    matching = home_page.product_names.filter(
        has_text=re.compile("hammer", re.IGNORECASE)
    )
    not_matching = home_page.product_names.filter(
        has_not_text=re.compile("hammer", re.IGNORECASE)
    )
    expect(not_matching).to_have_count(0)
    expect(matching.first).to_be_visible()


def test_search_without_matches_shows_message(home_page):
    home_page.search("zzzznotfound")

    expect(home_page.search_results).to_contain_text("There are no products found.")
    expect(home_page.product_names).to_have_count(0)
