"""Thin wrapper around the Toolshop REST API."""

import requests


class ToolshopClient:
    def __init__(self, base_url: str, timeout: float = 15):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers["Accept"] = "application/json"

    def _request(self, method: str, path: str, **kwargs) -> requests.Response:
        return self.session.request(
            method, f"{self.base_url}{path}", timeout=self.timeout, **kwargs
        )

    # Products
    def list_products(self, page: int = 1, **filters) -> requests.Response:
        return self._request("GET", "/products", params={"page": page, **filters})

    def list_categories(self) -> requests.Response:
        return self._request("GET", "/categories")

    def get_product(self, product_id: str) -> requests.Response:
        return self._request("GET", f"/products/{product_id}")

    def search_products(self, term: str) -> requests.Response:
        return self._request("GET", "/products/search", params={"q": term})

    # Users
    def login(self, email: str, password: str) -> requests.Response:
        return self._request(
            "POST", "/users/login", json={"email": email, "password": password}
        )

    def current_user(self, token: str | None = None) -> requests.Response:
        headers = {"Authorization": f"Bearer {token}"} if token else {}
        return self._request("GET", "/users/me", headers=headers)

    # Cart
    def create_cart(self) -> requests.Response:
        return self._request("POST", "/carts")

    def get_cart(self, cart_id: str) -> requests.Response:
        return self._request("GET", f"/carts/{cart_id}")

    def add_to_cart(
        self, cart_id: str, product_id: str, quantity: int
    ) -> requests.Response:
        return self._request(
            "POST",
            f"/carts/{cart_id}",
            json={"product_id": product_id, "quantity": quantity},
        )

    def update_quantity(
        self, cart_id: str, product_id: str, quantity: int
    ) -> requests.Response:
        return self._request(
            "PUT",
            f"/carts/{cart_id}/product/quantity",
            json={"product_id": product_id, "quantity": quantity},
        )

    def remove_from_cart(self, cart_id: str, product_id: str) -> requests.Response:
        return self._request("DELETE", f"/carts/{cart_id}/product/{product_id}")

    def delete_cart(self, cart_id: str) -> requests.Response:
        return self._request("DELETE", f"/carts/{cart_id}")

    def close(self) -> None:
        self.session.close()
