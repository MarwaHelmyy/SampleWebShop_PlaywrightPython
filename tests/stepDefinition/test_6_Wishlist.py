from pytest_bdd import scenarios, then

from conftest_cucumber import *

scenarios("C:/Users/mahelmy/PycharmProjects/SampleWebShop/features/WishList.feature")


@when(parsers.parse('User select from "{topMenucategory}" and open "{productname}" details'))
def select_topmenu_and_open_product_details(pages, topMenucategory, productname):
    pages.homepageObject.select_from_topMenuCategories(topMenucategory)
    pages.dasboardObject.open_product_details(productname)


@when("User can add product to wishlist")
def add_product_to_wishlist(pages):
    pages.wishlistObject.add_to_wishlist()


@then("product is successfully added to wishlist")
def product_is_added_to_wishlist(pages):
    print(pages.wishlistObject.resultmessage().text_content())
    expect(pages.wishlistObject.resultmessage()).to_have_text("The product has been added to your wishlist")
