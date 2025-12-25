Feature: User Dashboard

  Scenario Outline: User can select product and add it to cart
    Given User can login with "<email>" and "<password>"
    When  User hover to "<topMenucategory>" and select "<item>" and select "<productname>"
    And   Product is added to shopping cart
    And   User navigate to shopping cart to verify checkout
    And   User can checkout with "<countryname>" and "<city>" and "<address>" and "<zipcode>" and "<phone>"
    Then  order is successfully processed

    Examples:
      | email                  | password | topMenucategory | item        | productname | countryname | city  | address   | zipcode | phone  |
      | MariaTest100@gmail.com | 123456   | ElECTRONICS     | Cell phones | Phone Cover | Egypt       | Cairo | New cairo | 1234    | 123456 |