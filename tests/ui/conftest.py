import pytest

from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.product_page import ProductPage


@pytest.fixture(scope="session", autouse=True)
def _use_data_test_attribute(playwright):
    # Toolshop marks its elements with data-test, not data-testid.
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def home_page(page):
    home = HomePage(page)
    home.open()
    return home


@pytest.fixture
def login_page(page):
    login = LoginPage(page)
    login.open()
    return login


@pytest.fixture
def cart_page(page, in_stock_product):
    """An open cart that already holds one in-stock product."""
    product = ProductPage(page)
    product.open(in_stock_product["id"])
    product.add_to_cart()
    cart = CartPage(page)
    cart.open()
    return cart
