import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui


def test_added_product_is_in_cart(cart_page, in_stock_product):
    expect(cart_page.product_titles).to_have_count(1)
    expect(cart_page.product_titles).to_contain_text(in_stock_product["name"])
    expect(cart_page.quantity_input).to_have_value("1")
    expect(cart_page.total).to_have_text(f"${in_stock_product['price']:.2f}")


def test_changing_quantity_updates_total(cart_page, in_stock_product):
    cart_page.set_quantity(3)

    expect(cart_page.total).to_have_text(f"${in_stock_product['price'] * 3:.2f}")


def test_removing_product_empties_cart(cart_page, in_stock_product):
    cart_page.remove(in_stock_product["name"])

    expect(cart_page.empty_message).to_be_visible()
    expect(cart_page.product_titles).to_have_count(0)
