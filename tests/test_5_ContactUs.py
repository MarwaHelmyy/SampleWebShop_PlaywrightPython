import time
from pathlib import Path
import pytest
from playwright.sync_api import expect
import json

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
    enquiry = users['enquiry']

    pages.homepageObject.navigate_to_loginPage()
    pages.loginPageObject.loginSuccessfully(email, password)
    pages.homepageObject.open_contactusPage()
    pages.contactUsObject.contactus(enquiry)
    print(pages.contactUsObject.resultmessage().text_content())
    expect(pages.contactUsObject.resultmessage()).to_have_text("Your enquiry has been successfully sent to the store owner.")