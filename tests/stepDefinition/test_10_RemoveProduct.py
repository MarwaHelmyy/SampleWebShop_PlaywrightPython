from pytest_bdd import scenarios, then

from conftest_cucumber import *

scenarios("C:/Users/mahelmy/PycharmProjects/SampleWebShop/features/RemoveProduct.feature")


@when(parsers.parse('User select another product from "{topMenucategory_2}" and add "{productname_2}" to cart'))
def User_select_another_product(pages, topMenucategory_2, productname_2):
    pages.homepageObject.select_from_topMenuCategories(topMenucategory_2)
    pages.dasboardObject.add_Product_to_cart(productname_2)


@then(parsers.parse(
    'User can remove "{productname_2}" from shopping cart and verify that product is deleted from shopping cart'))
def User_can_remove_a_product(pages, productname_2):
    pages.homepageObject.navigate_to_ShoppingCart()
    pages.shoppingcarObject.remove_item(productname_2)
