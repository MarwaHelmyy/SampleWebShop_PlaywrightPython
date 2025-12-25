Feature: User can send Email to a friend

  Scenario Outline: User can send Email successfully
    Given User can login with "<email>" and "<password>"
    When  User select from "<topMenucategory>" and add "<productname>" to cart
    And   Product is added to shopping cart
    And   User can send Email to friend "<emailfriend>"
    Then  Email is successfully sent

    Examples:
      | email                  | password    | topMenucategory | productname            | emailfriend          |
      | MariamTest66@gmail.com | 12345678*Ma | APPAREL & SHOES | Blue and green Sneaker | MadonaTest@gmail.com |