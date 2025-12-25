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

first_user = test_data['users'][1]


@pytest.mark.parametrize('users', [first_user])
def test_loginSuccessfully(pages, users):
    email = users['userEmail']
    password = users['userPassword']
    topMenucategory = users['topMenucategory']
    productname = users['productname']
    topMenucategory_2 = users['topMenucategory_2']
    productname_2 = users['productname_2']

    pages.homepageObject.navigate_to_loginPage()
    pages.loginPageObject.loginSuccessfully(email, password)
    pages.homepageObject.select_from_topMenuCategories(topMenucategory)
    pages.dasboardObject.add_Product_to_cart(productname)
    expect(pages.dasboardObject.resultmessage()).to_have_text("The product has been added to your shopping cart")
    # add other product
    pages.homepageObject.select_from_topMenuCategories(topMenucategory_2)
    pages.dasboardObject.add_Product_to_cart(productname_2)
    expect(pages.dasboardObject.resultmessage()).to_have_text("The product has been added to your shopping cart")
    pages.homepageObject.navigate_to_ShoppingCart()
    # Remove the second product
    pages.shoppingcarObject.remove_item(productname_2)
