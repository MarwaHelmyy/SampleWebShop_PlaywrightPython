import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

# convert json to python

PROJECT_ROOT = Path(__file__).resolve().parent.parent  # Move up to project root
CREDENTIALS_PATH = PROJECT_ROOT / "data" / "loginData.json"
with open(CREDENTIALS_PATH, 'r', encoding='utf-8') as file:
    test_data = json.load(file)
    print(test_data)

first_user = test_data['users'][0]


@pytest.mark.parametrize('users', [first_user])
def test_loginSuccessfully(pages, users):
    email = users['userEmail']
    password = users['userPassword']
    topMenucategory = users['topMenucategory']
    item = users['item']
    productname = users['productname']
    countryname = users['countryname']
    city = users['city']
    address = users['address']
    zipcode = users['zipcode']
    phone = users['phone']

    pages.homepageObject.navigate_to_loginPage()
    pages.loginPageObject.loginSuccessfully(email, password)
    pages.homepageObject.hover_to_topMenuCategories(topMenucategory, item)
    pages.dasboardObject.add_Product_to_cart(productname)
    expect(pages.dasboardObject.resultmessage()).to_have_text("The product has been added to your shopping cart")
    pages.homepageObject.navigate_to_ShoppingCart()

    pages.shoppingcarObject.checkout_warning()
    pages.shoppingcarObject.verify_to_checkout()

    pages.checkoutObject.checkout_billingAddress(countryname, city, address, zipcode, phone)
    pages.checkoutObject.checkout_shippingAddress()
    pages.checkoutObject.checkout_shippingMethod()
    pages.checkoutObject.checkout_paymentMethod()
    pages.checkoutObject.checkout_paymentInformation()
    pages.checkoutObject.confirmOrder()
    print(pages.checkoutObject.resultMessage().text_content())
    expect(pages.checkoutObject.resultMessage()).to_have_text("Your order has been successfully processed!")

    order_id = pages.checkoutObject.navigate_to_invoice()
    pages.checkoutObject.order_id_informationOrder(order_id)
    pages.checkoutObject.get_latest_downloaded_pdf()
    pages.checkoutObject.verify_pdf_download()
    pages.checkoutObject.pdf_content()
