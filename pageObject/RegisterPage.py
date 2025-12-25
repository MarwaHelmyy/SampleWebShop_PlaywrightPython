from playwright.sync_api import Page


class RegisterPage:
    def __init__(self, page: Page):
        self.page = page

    def register(self, firstname, lastname, email, password):
        self.page.locator("#gender-female").click()
        self.page.locator("#FirstName").fill(firstname)
        self.page.locator("#LastName").fill(lastname)
        self.page.locator("#Email").fill(email)
        self.page.locator("#Password").fill(password)
        self.page.locator("#ConfirmPassword").fill(password)
        self.page.locator("#register-button").click()

    def resultMessage(self):
        return self.page.locator(".result")
