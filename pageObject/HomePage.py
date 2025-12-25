from playwright.sync_api import Page


class HomePage():
    def __init__(self, page: Page):
        self.page = page

    def navigate_to_registerPage(self):
        self.page.get_by_role("link", name="Register").click()

    def navigate_to_loginPage(self):
        self.page.get_by_role("link", name="Log in").click()

    def customer_info(self):
        return self.page.locator(".header-links .account")

    def hover_to_topMenuCategories(self, topMenucategory, item):
        topMenuCategories = self.page.locator("ul[class='top-menu'] li a")
        topMenuCategories.get_by_text(topMenucategory).hover()
        itemList = self.page.locator("ul[class='top-menu'] ul li")
        itemList.get_by_text(item).click()

    def select_from_topMenuCategories(self, topMenucategory):
        topMenuCategories = self.page.locator("ul[class='top-menu'] li a")
        topMenuCategories.get_by_text(topMenucategory).click()

    def navigate_to_ShoppingCart(self):
        self.page.locator("#topcartlink", has_text="Shopping cart").click()

    def open_contactusPage(self):
        self.page.evaluate("window.scrollBy(0, 1000);")
        self.page.locator("div[class='footer-menu-wrapper'] a[href='/contactus']").click()

    def openCustomerInfoPage(self):
        self.page.locator(".header-links .account").click()
