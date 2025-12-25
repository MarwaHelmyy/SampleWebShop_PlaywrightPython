from pytest_bdd import scenarios, then

from conftest_cucumber import *

scenarios("C:/Users/mahelmy/PycharmProjects/SampleWebShop/features/CustomerInfo.feature")


@when("User navigate to customer info page")
def user_navigate_to_customer_info_page(pages):
    pages.homepageObject.openCustomerInfoPage()


@when(parsers.parse('User enter "{password}" and "{newpassword}" and confirm password'))
def user_enter_password(pages, password, newpassword):
    pages.customerInfoObject.changePassword(password, newpassword)


@then("Password was changed")
def password_changed(pages):
    print(pages.customerInfoObject.resultmessage().text_content())
    expect(pages.customerInfoObject.resultmessage()).to_contain_text("Password was changed")
