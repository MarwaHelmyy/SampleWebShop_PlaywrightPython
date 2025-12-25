from pathlib import Path
import pytest
from playwright.sync_api import expect
import json

# convert json to python

PROJECT_ROOT = Path(__file__).resolve().parent.parent  # Move up to project root
CREDENTIALS_PATH = PROJECT_ROOT / "data" / "registrationData.json"
with open(CREDENTIALS_PATH, 'r', encoding='utf-8') as file:
    test_data = json.load(file)
    print(test_data)

register_user = test_data['users']

@pytest.mark.parametrize('users', [register_user])
def test_registerUser(pages, users):
    firstname = users['firstname']
    lastname = users['lastname']
    email = users['email']
    password = users['password']
    pages.homepageObject.navigate_to_registerPage()
    pages.registerPageObject.register(firstname, lastname,email, password)
    expect(pages.registerPageObject.resultMessage()).to_have_text("Your registration completed")
    print(pages.registerPageObject.resultMessage().text_content())
