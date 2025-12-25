from playwright.sync_api import Page


class SearchProductPage():
    def __init__(self, page: Page):
        self.page = page

    def search_for_product(self, productname, desiredproduct):
        self.page.locator("#small-searchterms").fill(productname)
        products = self.page.locator(".ui-menu-item")
        products.get_by_text(desiredproduct).click()

    def redeem_card(self, recipientname, recipientemail):
        self.page.locator(".add-to-cart-button").click()
        validationMessage = self.page.locator("#bar-notification")
        self.page.locator("#bar-notification").wait_for(state="visible")
        # expect(validationMessage).to_be_visible(timeout=3000)
        print(validationMessage.inner_text())
        self.page.locator("#giftcard_2_RecipientName").fill(recipientname)
        self.page.locator("#giftcard_2_RecipientEmail").fill(recipientemail)
        self.page.locator(".add-to-cart-button").click()
        self.page.wait_for_timeout(2000)

    def resultmessage(self):
        self.page.locator("#bar-notification").wait_for(state="visible")
        return self.page.locator("#bar-notification")
