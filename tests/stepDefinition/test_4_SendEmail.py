from pytest_bdd import scenarios, then

from conftest_cucumber import *

scenarios("C:/Users/mahelmy/PycharmProjects/SampleWebShop/features/SendEmail.feature")


@when(parsers.parse('User can send Email to friend "{emailfriend}"'))
def user_can_send_email(pages, emailfriend):
    pages.sendemailObject.send_email(emailfriend)


@then('Email is successfully sent')
def email_is_successful(pages):
    print(pages.sendemailObject.resultmessage().text_content())
    expect(pages.sendemailObject.resultmessage()).to_have_text("Your message has been sent.")
