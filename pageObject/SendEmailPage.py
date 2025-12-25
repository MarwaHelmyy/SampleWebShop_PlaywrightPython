from playwright.sync_api import Page


class SendEmailPage():
    def __init__(self, page: Page):
        self.page = page

    def send_email(self, emailfriend):
        # self.page.wait_for_timeout(2000)
        self.page.locator(".email-a-friend-button").click()
        self.page.locator("#FriendEmail").fill(emailfriend)
        self.page.locator("form div input[type='submit']").click()

    def resultmessage(self):
        return self.page.locator(".result")
