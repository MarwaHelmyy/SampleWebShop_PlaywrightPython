from playwright.sync_api import expect
from pytest_bdd import given, parsers, then, scenarios

scenarios("C:/Users/mahelmy/PycharmProjects/SampleWebShop/features/Registration.feature")


@given(parsers.parse('User can register with "{firstname}" and "{lastname}" and "{email}" and "{password}"'))
def user_register_data(pages, firstname, lastname, email, password):
    pages.homepageObject.navigate_to_registerPage()
    pages.registerPageObject.register(firstname, lastname, email, password)


@then('message is successfully displayed')
def register_successfully(pages):
    expect(pages.registerPageObject.resultMessage()).to_have_text("Your registration completed")
    print(pages.registerPageObject.resultMessage().text_content())
