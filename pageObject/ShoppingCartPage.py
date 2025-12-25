from playwright.sync_api import expect, Page


class ShoppingcartPage():
    def __init__(self, page: Page):
        self.page = page

    def checkout_warning(self):
        self.page.get_by_role("button", name="Checkout").click()
        locator = self.page.locator("div p")
        expect(locator).to_have_text("Please accept the terms of service before the next step.")
        self.page.locator(".ui-icon-closethick").click()

    def verify_to_checkout(self):
        self.page.locator("#termsofservice").click()
        self.page.get_by_role("button", name="Checkout").click()

    def continue_shopping(self):
        self.page.get_by_role("button", name="Continue shopping").click()

    def update_shopping_cart(self):
        self.page.get_by_role("button", name="Update shopping cart").click()

    def remove_item(self, productname):
        product_row = self.page.locator(
            ".cart-item-row",
            has=self.page.locator(".product-name", has_text=productname)
        )
        remove_button = product_row.locator("input[type='checkbox']")
        remove_button.click()
        self.page.get_by_role("button", name="Update shopping cart").click()
        expect(self.page.locator(".cart-item-row",
                                 has=self.page.locator(".product-name"))).not_to_have_text(productname)

    def count_product_shoppingcart(self):
        return self.page.locator(".cart-item-row").count()
