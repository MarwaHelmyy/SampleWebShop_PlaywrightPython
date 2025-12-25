from playwright.sync_api import Page


class DasbhboardPage():
    def __init__(self, page: Page):
        self.page = page

    def add_Product_to_cart(self, productname):
        product_Titles = self.page.locator(".product-title a")
        product_Titles.get_by_text(productname).click()
        assert (self.page.locator("h1").text_content().strip() == productname)
        self.page.locator(".add-to-cart-button").click()

    def open_product_details(self, productname):
        product_Titles = self.page.locator(".product-title a")
        product_Titles.get_by_text(productname).click()

    def resultmessage(self):
        return self.page.locator(".content")
        # expect(result).to_have_text("The product has been added to your shopping cart")
        # text = result.text_content()  # return String
        # assert "The product has been added to your shopping cart" in text

    def add_products(self):
        product_Titles = self.page.locator(".product-title a")
        for i in range(product_Titles.count()):
            product_Titles.nth(i).click()
            self.page.wait_for_timeout(2000)
            if (self.page.locator(".add-to-cart-button")).is_visible():
                self.page.locator(".add-to-cart-button").click()
                self.page.go_back()
            else:
                self.page.go_back()
