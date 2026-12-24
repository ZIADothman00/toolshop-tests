import pytest

pytestmark = pytest.mark.api


@pytest.fixture
def cart_id(api):
    response = api.create_cart()
    assert response.status_code == 201
    cart_id = response.json()["id"]
    yield cart_id
    api.delete_cart(cart_id)


def cart_quantities(api, cart_id):
    """Return the cart as {product id: quantity}."""
    response = api.get_cart(cart_id)
    assert response.status_code == 200
    return {i["product_id"]: i["quantity"] for i in response.json()["cart_items"]}


def test_new_cart_is_empty(api, cart_id):
    assert cart_quantities(api, cart_id) == {}


def test_add_product_to_cart(api, cart_id, in_stock_product):
    product_id = in_stock_product["id"]

    assert api.add_to_cart(cart_id, product_id, 2).status_code == 200

    assert cart_quantities(api, cart_id) == {product_id: 2}


def test_update_quantity(api, cart_id, in_stock_product):
    product_id = in_stock_product["id"]
    assert api.add_to_cart(cart_id, product_id, 1).status_code == 200

    assert api.update_quantity(cart_id, product_id, 3).status_code == 200

    assert cart_quantities(api, cart_id) == {product_id: 3}


@pytest.mark.parametrize("quantity", [0, -1])
def test_quantity_below_one_is_rejected(api, cart_id, in_stock_product, quantity):
    response = api.add_to_cart(cart_id, in_stock_product["id"], quantity)

    assert response.status_code == 422
    assert "quantity" in response.json()["errors"]
    assert cart_quantities(api, cart_id) == {}


def test_remove_product_from_cart(api, cart_id, in_stock_product):
    product_id = in_stock_product["id"]
    assert api.add_to_cart(cart_id, product_id, 1).status_code == 200

    assert api.remove_from_cart(cart_id, product_id).status_code == 204

    assert cart_quantities(api, cart_id) == {}


def test_deleted_cart_is_gone(api):
    cart_id = api.create_cart().json()["id"]

    assert api.delete_cart(cart_id).status_code == 204

    assert api.get_cart(cart_id).status_code == 404
