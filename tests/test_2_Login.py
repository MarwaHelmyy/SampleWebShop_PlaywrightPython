import json
from pathlib import Path

import pytest
from playwright.sync_api import expect

# convert json to python

PROJECT_ROOT = Path(__file__).resolve().parent.parent  # Move up to project root
CREDENTIALS_PATH = PROJECT_ROOT / "data" / "login.json"
with open(CREDENTIALS_PATH, 'r', encoding='utf-8') as file:
    test_data = json.load(file)
    print(test_data)

register_user_list = test_data['users']


@pytest.mark.parametrize('users', register_user_list)
def test_loginSuccessfully(pages, users):
    email = users['userEmail']
    password = users['userPassword']
    pages.homepageObject.navigate_to_loginPage()
    pages.loginPageObject.loginSuccessfully(email, password)
    expect(pages.homepageObject.customer_info()).to_have_text(email)


@pytest.mark.parametrize('users', register_user_list)
def test_invalid_login(pages, users):
    email = users['userEmail']
    password = users['userPassword']
    pages.homepageObject.navigate_to_loginPage()
    pages.loginPageObject.loginFailed(email, password)
    print(pages.loginPageObject.resultMessage().text_content())
    expect(pages.loginPageObject.resultMessage()).to_contain_text("The credentials provided are incorrect")
