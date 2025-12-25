from playwright.sync_api import expect
from pytest_bdd import given, parsers, when


@given(parsers.parse('User can login with "{email}" and "{password}"'))
def user_login_successfully(pages, email, password):
    pages.homepageObject.navigate_to_loginPage()
    pages.loginPageObject.loginSuccessfully(email, password)


@when(parsers.parse('User hover to "{topMenucategory}" and select "{item}" and select "{productname}"'))
def use_hover_topCategory(pages, topMenucategory, item, productname):
    pages.homepageObject.hover_to_topMenuCategories(topMenucategory, item)
    pages.dasboardObject.add_Product_to_cart(productname)


@when(parsers.parse('User select from "{topMenucategory}" and add "{productname}" to cart'))
def use_select_topCategory(pages, topMenucategory, productname):
    pages.homepageObject.select_from_topMenuCategories(topMenucategory)
    pages.dasboardObject.add_Product_to_cart(productname)


@when("Product is added to shopping cart")
def product_is_added_to_shopping_cart(pages):
    print(pages.searchProductObject.resultmessage().text_content())
    expect(pages.searchProductObject.resultmessage()).to_have_text("The product has been added to your shopping cart")


@when("User navigate to shopping cart to verify checkout")
def user_navigate_to_shopping_cart(pages):
    pages.homepageObject.navigate_to_ShoppingCart()
    pages.shoppingcarObject.checkout_warning()
    pages.shoppingcarObject.verify_to_checkout()


@when(
    parsers.parse('User can checkout with "{countryname}" and "{city}" and "{address}" and "{zipcode}" and "{phone}"'))
def user_can_checkout(pages, countryname, city, address, zipcode, phone):
    pages.checkoutObject.checkout_billingAddress(countryname, city, address, zipcode, phone)
    pages.checkoutObject.checkout_shippingAddress()
    pages.checkoutObject.checkout_shippingMethod()
    pages.checkoutObject.checkout_paymentMethod()
    pages.checkoutObject.checkout_paymentInformation()
    pages.checkoutObject.confirmOrder()
