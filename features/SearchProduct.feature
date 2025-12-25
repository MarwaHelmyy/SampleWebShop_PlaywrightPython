Feature: User can auto search for a product

  Scenario Outline: User can auto search for a product
    Given User can login with "<email>" and "<password>"
    When  User can auto search for a "<productname>" and select "<desiredproduct>" from options
    And   User can redeem card "<recipientname>" and "<recipientemail>"
    And  Product is added to shopping cart

    Examples:
      | email                  | password    | productname | desiredproduct       | recipientname | recipientemail         |
      | MariamTest66@gmail.com | 12345678*Ma | Gift        | 25 Virtual Gift Card | Maria Test    | MariaTest100@gmail.com |


