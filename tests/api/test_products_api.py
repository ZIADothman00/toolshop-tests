import pytest

pytestmark = pytest.mark.api


def test_list_products_returns_valid_products(api):
    response = api.list_products(page=1)

    assert response.status_code == 200
    body = response.json()
    assert body["current_page"] == 1
    assert body["data"], "expected at least one product"

    for product in body["data"]:
        assert product["id"]
        assert product["name"]
        assert product["price"] > 0, f"invalid price for {product['name']}"
        assert isinstance(product["in_stock"], bool)


def test_get_product_returns_requested_product(api, in_stock_product):
    response = api.get_product(in_stock_product["id"])

    assert response.status_code == 200
    assert response.json()["name"] == in_stock_product["name"]


def test_get_unknown_product_returns_404(api):
    response = api.get_product("does-not-exist")

    assert response.status_code == 404
    assert response.json()["message"] == "Requested item not found"


def test_search_without_matches_returns_empty_list(api):
    response = api.search_products("zzzznotfound")

    assert response.status_code == 200
    assert response.json()["data"] == []
