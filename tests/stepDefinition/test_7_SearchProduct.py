from pytest_bdd import scenarios

from conftest_cucumber import *

scenarios("C:/Users/mahelmy/PycharmProjects/SampleWebShop/features/SearchProduct.feature")


@when(parsers.parse('User can auto search for a "{productname}" and select "{desiredproduct}" from options'))
def user_search_for_product(pages, productname, desiredproduct):
    pages.searchProductObject.search_for_product(productname, desiredproduct)


@when(parsers.parse('User can redeem card "{recipientname}" and "{recipientemail}"'))
def user_redeem_card(pages, recipientname, recipientemail):
    pages.searchProductObject.redeem_card(recipientname, recipientemail)
