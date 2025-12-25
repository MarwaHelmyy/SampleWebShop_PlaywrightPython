from playwright.sync_api import Page


class CustomerInfoPage():
    def __init__(self, page: Page):
        self.page = page

    def changePassword(self, password, newpassword):
        self.page.locator("a[href='/customer/changepassword']").click()
        self.page.locator("#OldPassword").fill(password)
        self.page.locator("#NewPassword").fill(newpassword)
        self.page.locator("#ConfirmNewPassword").fill(newpassword)
        self.page.locator(".change-password-button").click()

    def resultmessage(self):
        return self.page.locator(".result")

    def list_myAccount(self):
        lists_myaccount = self.page.locator(".list li a")
        for i in range(lists_myaccount.count()):
            lists_myaccount.nth(i).click()
            self.page.wait_for_timeout(2000)
            # print(lists_myaccount.nth(i).inner_text())
            page_blockName = self.page.locator("h1").inner_text().split("-")[1].strip()
            # print(self.page.locator(".account-page").inner_text() + "\n")
            assert (page_blockName == lists_myaccount.nth(i).inner_text())
