@login @regression
Feature: Empty field validation on Login page

  Background:
    Given the user is on the login page

  @empty_login
  Scenario: User ID error when leaving User ID empty
    When the user clicks on User ID field and then clicks on Password field without entering data
    Then the inline error message "Please enter your User ID" should be displayed

  @empty_login
  Scenario: Password error when leaving Password empty
    When the user clicks on Password field and then clicks on User ID field without entering data
    Then the inline error message "Please enter your Password" should be displayed
