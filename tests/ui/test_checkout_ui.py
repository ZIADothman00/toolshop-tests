import re

import pytest
from playwright.sync_api import expect

from pages.checkout_page import CheckoutPage

pytestmark = pytest.mark.ui


def test_guest_can_complete_checkout(cart_page):
    checkout = CheckoutPage(cart_page.page)

    checkout.start()
    checkout.continue_as_guest("test.guest@example.com", "Test", "Guest")
    checkout.fill_address("NL", "1012AB", "1")
    checkout.pay("cash-on-delivery")
    checkout.confirm_order()

    expect(checkout.confirmation).to_contain_text("Thanks for your order!")
    expect(checkout.confirmation).to_contain_text(re.compile(r"INV-\d+"))
    # The cart is used up, so its link leaves the menu.
    expect(cart_page.cart_link).to_have_count(0)
