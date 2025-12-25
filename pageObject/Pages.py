from pageObject.CheckoutPage import CheckoutPage
from pageObject.ContactUs import ContactUsPage
from pageObject.CustomerInfoPage import CustomerInfoPage
from pageObject.DashboardPage import DasbhboardPage
from pageObject.HomePage import HomePage
from pageObject.LoginPage import LoginPage
from pageObject.RegisterPage import RegisterPage
from pageObject.SearchProduct import SearchProductPage
from pageObject.SendEmailPage import SendEmailPage
from pageObject.ShoppingCartPage import ShoppingcartPage
from pageObject.WishlistPage import WishlistPage


# from pageObject.WishlistPage import WishlistPage


class Pages:
    def __init__(self, browserInstance):
        self.homepageObject = HomePage(browserInstance)
        self.registerPageObject = RegisterPage(browserInstance)
        self.loginPageObject = LoginPage(browserInstance)
        self.dasboardObject = DasbhboardPage(browserInstance)
        self.shoppingcarObject = ShoppingcartPage(browserInstance)
        self.checkoutObject = CheckoutPage(browserInstance)
        self.sendemailObject = SendEmailPage(browserInstance)
        self.contactUsObject = ContactUsPage(browserInstance)
        self.wishlistObject = WishlistPage(browserInstance)
        self.searchProductObject = SearchProductPage(browserInstance)
        self.customerInfoObject = CustomerInfoPage(browserInstance)
