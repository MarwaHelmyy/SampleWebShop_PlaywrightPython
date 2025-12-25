Feature: User can change password after login

  Scenario Outline: User can change password from customer info page
    Given User can login with "<email>" and "<password>"
    When  User navigate to customer info page
    And   User enter "<password>" and "<newpassword>" and confirm password
    Then  Password was changed


    Examples:
      | email                  | password | newpassword |
      | MadonaTest51@gmail.com | 12345678 | 123456      |