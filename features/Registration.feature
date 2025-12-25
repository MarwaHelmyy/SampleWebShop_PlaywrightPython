Feature: User Registration

  Scenario Outline: User can register successfully
    Given User can register with "<firstname>" and "<lastname>" and "<email>" and "<password>"
    Then  message is successfully displayed

    Examples:
      | firstname | lastname | email                  | password    |
      | Maria     | Test     | MariamTest67@gmail.com | 12345678*Ma |