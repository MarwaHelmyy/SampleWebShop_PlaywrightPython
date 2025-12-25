from playwright.sync_api import Page


class LoginPage():
    def __init__(self, page: Page):
        self.page = page

    def loginSuccessfully(self, email, password):
        self.page.locator("#Email").fill(email)
        self.page.locator("#Password").fill(password)
        self.page.get_by_role("button", name="Log in").click()

    def loginFailed(self, email, password):
        self.page.locator("#Email").fill(email)
        self.page.locator("#Password").fill(password + "xxx")
        self.page.get_by_role("button", name="Log in").click()

    def resultMessage(self):
        return (self.page.locator(".validation-summary-errors"))
