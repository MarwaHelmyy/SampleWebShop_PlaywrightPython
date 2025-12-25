Feature: User can select more than one product and delete one of them

  Scenario Outline: Product can be deleted successfully
    Given User can login with "<email>" and "<password>"
    When  User select from "<topMenucategory>" and add "<productname>" to cart
    And   Product is added to shopping cart
    And   User select another product from "<topMenucategory_2>" and add "<productname_2>" to cart
    And   Product is added to shopping cart
    Then   User can remove "<productname_2>" from shopping cart and verify that product is deleted from shopping cart

    Examples:
      | email                  | password | topMenucategory | productname            | topMenucategory_2 | productname_2 |
      | MariaTest100@gmail.com | 123456   | APPAREL & SHOES | Blue and green Sneaker | DIGITAL DOWNLOADS | 3rd Album     |