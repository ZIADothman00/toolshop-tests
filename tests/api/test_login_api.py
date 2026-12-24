import pytest

pytestmark = pytest.mark.api


@pytest.mark.parametrize(
    ("email", "password"),
    [
        pytest.param("nobody@example.com", "not-a-real-password", id="unknown-user"),
        pytest.param("", "", id="empty-fields"),
    ],
)
def test_invalid_login_is_rejected(api, email, password):
    response = api.login(email, password)

    assert response.status_code == 401
    assert "access_token" not in response.json()


@pytest.mark.parametrize("token", [None, "invalid-token"], ids=["none", "invalid"])
def test_profile_requires_valid_token(api, token):
    assert api.current_user(token).status_code == 401


def test_valid_login_gives_access_to_profile(api, credentials):
    email, password = credentials

    response = api.login(email, password)

    assert response.status_code == 200
    profile = api.current_user(response.json()["access_token"])
    assert profile.status_code == 200
    assert profile.json()["email"] == email
