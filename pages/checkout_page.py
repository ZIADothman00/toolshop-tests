"""Page Object for the checkout steps that follow the cart."""

import re

from playwright.sync_api import Page, expect


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.payment_success = page.get_by_test_id("payment-success-message")
        self.confirmation = page.locator("#order-confirmation")
        self.finish_button = page.get_by_test_id("finish")

    def start(self) -> None:
        self.page.get_by_test_id("proceed-1").click()

    def continue_as_guest(self, email: str, first_name: str, last_name: str) -> None:
        self.page.get_by_role("tab", name="Guest").click()
        self.page.get_by_test_id("guest-email").fill(email)
        self.page.get_by_test_id("guest-first-name").fill(first_name)
        self.page.get_by_test_id("guest-last-name").fill(last_name)
        self.page.get_by_test_id("guest-submit").click()
        self.page.get_by_test_id("proceed-2-guest").click()

    def fill_address(self, country: str, postal_code: str, house_number: str) -> None:
        self.page.get_by_test_id("country").select_option(country)
        self.page.get_by_test_id("postal_code").fill(postal_code)
        self.page.get_by_test_id("house_number").fill(house_number)
        self.page.get_by_test_id("house_number").press("Tab")
        # The shop looks up the rest, and later rejects any other city.
        for field in ("street", "city", "state"):
            expect(self.page.get_by_test_id(field)).to_have_value(re.compile(r"\S"))
        self.page.get_by_test_id("proceed-3").click()

    def pay(self, method: str) -> None:
        self.page.get_by_test_id("payment-method").select_option(method)
        self.finish_button.click()
        self.payment_success.wait_for()

    def confirm_order(self) -> None:
        expect(self.finish_button).to_have_text(re.compile("Confirm"))
        self.finish_button.click()
