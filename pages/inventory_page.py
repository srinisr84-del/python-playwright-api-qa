# Author: Srinivasa Raja (Independent Individual — India)
# Created: 2026-12-26 | Status: Clean-Room Fresh Build (Personal Fedora Laptop)
# IP Declaration: Zero prior-employer code, client data, or proprietary assets used.
# License: MIT

from playwright.sync_api import Locator, Page


class InventoryPage:
    """Page Object for SauceDemo product catalog screen."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.inventory_list: Locator = page.locator(".inventory_list")
        self.add_backpack_btn: Locator = page.locator(
            'button[data-test="add-to-cart-sauce-labs-backpack"]'
        )
        self.cart_badge: Locator = page.locator(".shopping_cart_badge")

    def add_backpack_to_cart(self) -> None:
        self.add_backpack_btn.click()
