Feature: User can send Email to a friend

  Scenario Outline: User can send Email successfully
    Given User can login with "<email>" and "<password>"
    When  User can open contact us page
    Then  User can send enquiry and "<enquiry>" is successfully sent

    Examples:
      | email                  | password    | enquiry            |
      | MariamTest66@gmail.com | 12345678*Ma | Please contact me! |