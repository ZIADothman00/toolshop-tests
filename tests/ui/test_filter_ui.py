import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui


def test_category_filter_shows_only_that_category(home_page, api, categories):
    response = api.list_products(by_category=categories["Hammer"])
    expected = [product["name"] for product in response.json()["data"]]
    assert expected, "the shop has no hammers to filter"

    home_page.filter_by_category("Hammer")

    expect(home_page.product_names).to_have_count(len(expected))
    shown = [name.strip() for name in home_page.product_names.all_text_contents()]
    assert sorted(shown) == sorted(expected)


def test_clearing_category_filter_restores_products(home_page):
    before = [n.strip() for n in home_page.product_names.all_text_contents()]
    home_page.filter_by_category("Hammer")
    expect(home_page.product_names.first).not_to_have_text(before[0])

    home_page.clear_category("Hammer")

    expect(home_page.product_names).to_have_text(before)
