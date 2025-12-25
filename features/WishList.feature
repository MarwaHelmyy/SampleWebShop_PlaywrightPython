Feature: User can add product to wishlist

  Scenario Outline: User can add product to wishlist
    Given User can login with "<email>" and "<password>"
    When  User select from "<topMenucategory>" and open "<productname>" details
    And   User can add product to wishlist
    Then  product is successfully added to wishlist

    Examples:
      | email                  | password    | topMenucategory | productname                 |
      | MariamTest66@gmail.com | 12345678*Ma | JEWELRY         | Black & White Diamond Heart |