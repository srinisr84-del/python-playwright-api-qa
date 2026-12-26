# Author: Srinivasa Raja (Independent Individual — India)
# Created: 2026-12-26 | Status: Clean-Room Fresh Build (Personal Fedora Laptop)
# IP Declaration: Zero prior-employer code, client data, or proprietary assets used.
# License: MIT

from playwright.sync_api import Locator, Page


class LoginPage:
    """Page Object for SauceDemo authentication screen."""

    URL = "https://www.saucedemo.com/"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.username_input: Locator = page.locator('[data-test="username"]')
        self.password_input: Locator = page.locator('[data-test="password"]')
        self.login_button: Locator = page.locator('[data-test="login-button"]')
        self.error_banner: Locator = page.locator('[data-test="error"]')

    def open(self) -> None:
        self.page.goto(self.URL, wait_until="domcontentloaded")

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
