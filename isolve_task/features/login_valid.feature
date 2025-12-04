@login @regression
Feature: Login with valid user

  Background:
    Given the user is on the login page

  @valid_login
  Scenario: Login with valid username and password
    When the user enters valid username and password
    And the user clicks the Login button
    Then the user should be navigated to the home page