from pytest_bdd import scenarios, then

from conftest_cucumber import *

scenarios("C:/Users/mahelmy/PycharmProjects/SampleWebShop/features/Dashboard.feature")


@then("order is successfully processed")
def message_success(pages):
    print(pages.checkoutObject.resultMessage().text_content())
    expect(pages.checkoutObject.resultMessage()).to_have_text("Your order has been successfully processed!")
