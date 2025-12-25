from pytest_bdd import scenarios, then

from conftest_cucumber import *

scenarios("C:/Users/mahelmy/PycharmProjects/SampleWebShop/features/InvoiceAfterPurchase.feature")


@then("order is successfully processed")
def message_success(pages):
    print(pages.checkoutObject.resultMessage().text_content())
    expect(pages.checkoutObject.resultMessage()).to_have_text("Your order has been successfully processed!")


@then("User can download the invoice and verify PDF is downloaded")
def download_pdf(pages):
    order_id = pages.checkoutObject.navigate_to_invoice()
    pages.checkoutObject.order_id_informationOrder(order_id)

    pages.checkoutObject.get_latest_downloaded_pdf()
    pages.checkoutObject.verify_pdf_download()
