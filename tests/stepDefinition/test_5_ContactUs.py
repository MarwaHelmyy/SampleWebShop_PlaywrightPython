from pytest_bdd import then, scenarios

from conftest_cucumber import *

scenarios("C:/Users/mahelmy/PycharmProjects/SampleWebShop/features/ContactUs.feature")


@when("User can open contact us page")
def open_contact_us_page(pages):
    pages.homepageObject.open_contactusPage()


@then(parsers.parse('User can send enquiry and "{enquiry}" is successfully sent'))
def send_enquiry(pages, enquiry):
    pages.contactUsObject.contactus(enquiry)
    print(pages.contactUsObject.resultmessage().text_content())
    expect(pages.contactUsObject.resultmessage()).to_have_text(
        "Your enquiry has been successfully sent to the store owner.")
