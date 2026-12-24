import os

import pytest

from api.client import ToolshopClient


@pytest.fixture(scope="session")
def api():
    client = ToolshopClient(
        os.getenv("API_URL", "https://api.practicesoftwaretesting.com")
    )
    yield client
    client.close()


@pytest.fixture(scope="session")
def in_stock_product(api):
    """Pick a product at run time, because the shop's data is reset regularly."""
    response = api.list_products()
    assert response.status_code == 200
    for product in response.json()["data"]:
        if product["in_stock"]:
            return product
    pytest.fail("no product in stock on page 1")


@pytest.fixture(scope="session")
def credentials():
    """Demo account, read from the environment so no password is in the code."""
    email = os.getenv("TOOLSHOP_EMAIL")
    password = os.getenv("TOOLSHOP_PASSWORD")
    if not (email and password):
        pytest.skip("set TOOLSHOP_EMAIL and TOOLSHOP_PASSWORD to run this test")
    return email, password


@pytest.fixture(scope="session")
def categories(api):
    """Category ids by name. The ids change when the shop's data is reset."""
    response = api.list_categories()
    assert response.status_code == 200
    return {category["name"]: category["id"] for category in response.json()}
