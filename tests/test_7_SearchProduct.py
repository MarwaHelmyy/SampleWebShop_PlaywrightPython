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

first_user = test_data['users'][3]


@pytest.mark.parametrize('users', [first_user])
def test_loginSuccessfully(pages, users):
    email = users['userEmail']
    password = users['userPassword']
    productname = users['productname']
    desiredproduct = users['desiredproduct']
    recipientname = users['recipientname']
    recipientemail = users['recipientemail']
    pages.homepageObject.navigate_to_loginPage()
    pages.loginPageObject.loginSuccessfully(email, password)
    pages.searchProductObject.search_for_product(productname, desiredproduct)
    pages.searchProductObject.redeem_card(recipientname, recipientemail)
    print(pages.searchProductObject.resultmessage().text_content())
    expect(pages.searchProductObject.resultmessage()).to_have_text("The product has been added to your shopping cart")
