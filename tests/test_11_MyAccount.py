import json
from pathlib import Path

import pytest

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

    pages.homepageObject.navigate_to_loginPage()
    pages.loginPageObject.loginSuccessfully(email, password)
    pages.homepageObject.openCustomerInfoPage()
    pages.customerInfoObject.list_myAccount()
