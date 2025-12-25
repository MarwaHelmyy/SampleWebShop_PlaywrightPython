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

first_user = test_data['users'][2]


@pytest.mark.parametrize('users', [first_user])
def test_loginSuccessfully(pages, users):
    email = users['userEmail']
    password = users['userPassword']
    topMenucategory = users['topMenucategory']
    productname = users['productname']
    pages.homepageObject.navigate_to_loginPage()
    pages.loginPageObject.loginSuccessfully(email, password)
    pages.homepageObject.select_from_topMenuCategories(topMenucategory)
    pages.dasboardObject.open_product_details(productname)
    pages.wishlistObject.add_to_wishlist()
    print(pages.wishlistObject.resultmessage().text_content())
    expect(pages.wishlistObject.resultmessage()).to_have_text("The product has been added to your wishlist")
