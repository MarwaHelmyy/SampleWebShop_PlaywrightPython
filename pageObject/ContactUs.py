from playwright.sync_api import Page


class ContactUsPage:
    def __init__(self, page: Page):
        self.page = page

    def contactus(self, enquiry):
        self.page.locator("#Enquiry").fill(enquiry)
        self.page.locator("form div input[type='submit']").click()

    def resultmessage(self):
        return self.page.locator(".result")
