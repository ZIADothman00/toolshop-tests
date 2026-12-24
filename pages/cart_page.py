"""Page Object for the cart, the first step of the checkout."""

from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_link = page.get_by_test_id("nav-cart")
        self.product_titles = page.get_by_test_id("product-title")
        self.quantity_input = page.get_by_test_id("product-quantity")
        self.total = page.get_by_test_id("cart-total")
        self.empty_message = page.get_by_text("The cart is empty")

    def open(self) -> None:
        # Use the link: it is how a customer gets here with a cart.
        self.cart_link.click()
        self.product_titles.first.wait_for()

    def set_quantity(self, quantity: int) -> None:
        self.quantity_input.fill(str(quantity))
        self.quantity_input.press("Tab")

    def remove(self, product_name: str) -> None:
        # The remove button has no data-test attribute or accessible name.
        row = self.page.get_by_role("row").filter(has_text=product_name)
        row.locator("a.btn-danger").click()
