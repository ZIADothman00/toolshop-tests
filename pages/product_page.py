"""Page Object for a product's detail page."""

from playwright.sync_api import Page


class ProductPage:
    def __init__(self, page: Page):
        self.page = page
        self.name = page.get_by_test_id("product-name")
        self.add_button = page.get_by_test_id("add-to-cart")
        self.cart_badge = page.get_by_test_id("cart-quantity")

    def open(self, product_id: str) -> None:
        self.page.goto(f"/product/{product_id}")
        self.name.wait_for()

    def add_to_cart(self) -> None:
        self.add_button.click()
        # The badge only appears once the shop has saved the cart.
        self.cart_badge.wait_for()
