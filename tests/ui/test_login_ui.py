import re

import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui


def test_invalid_login_shows_error(login_page):
    login_page.login("nobody@example.com", "not-a-real-password")

    expect(login_page.error).to_have_text("Invalid email or password")
    expect(login_page.page).to_have_url(re.compile("/auth/login$"))


def test_empty_login_shows_required_messages(login_page):
    login_page.submit_button.click()

    expect(login_page.form).to_contain_text("Email is required")
    expect(login_page.form).to_contain_text("Password is required")


def test_valid_login_opens_account(login_page, credentials):
    login_page.login(*credentials)

    expect(login_page.page).to_have_url(re.compile("/account"))
