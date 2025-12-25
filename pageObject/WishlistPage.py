from playwright.sync_api import Page


class WishlistPage():
    def __init__(self, page: Page):
        self.page = page

    def add_to_wishlist(self):
        self.page.locator(".add-to-wishlist-button").click()

    def resultmessage(self):
        return self.page.locator(".content")
