# Author: [Principal Legal Name] (Independent Individual — India)
# Created: 2026-12-26 | Status: Clean-Room Fresh Build (Personal Fedora Laptop)
# IP Declaration: Zero prior-employer code, client data, or proprietary assets used.
# License: MIT

import re

import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.ui
def test_valid_login_and_add_to_cart(page: Page) -> None:
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url(re.compile(r"inventory\.html"))
    expect(inventory_page.inventory_list).to_be_visible()

    inventory_page.add_backpack_to_cart()
    expect(inventory_page.cart_badge).to_have_text("1")


@pytest.mark.ui
def test_locked_out_user_shows_error(page: Page) -> None:
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")

    expect(login_page.error_banner).to_be_visible()
    expect(login_page.error_banner).to_contain_text("locked out")


@pytest.mark.ui
def test_missing_password_validation(page: Page) -> None:
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user", "")

    expect(login_page.error_banner).to_be_visible()
    expect(login_page.error_banner).to_contain_text("Password is required")
