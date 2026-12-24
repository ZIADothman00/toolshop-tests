import pytest

pytestmark = pytest.mark.api


@pytest.mark.parametrize("category", ["Hammer", "Pliers"])
def test_filter_by_category(api, categories, category):
    response = api.list_products(by_category=categories[category])

    assert response.status_code == 200
    products = response.json()["data"]
    assert products
    assert {product["category"]["name"] for product in products} == {category}


def test_filter_by_price_range(api):
    response = api.list_products(between="price,10,20")

    assert response.status_code == 200
    products = response.json()["data"]
    assert products
    assert all(10 <= product["price"] <= 20 for product in products)
