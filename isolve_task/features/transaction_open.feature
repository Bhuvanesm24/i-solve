@view_statement @statement @regression
Feature: View Last 10 Transactions

  Background:
    Given the user is on the login page

  @view_last_10_transactions
  Scenario: Open statement and verify last 10 transactions
    And the user is logged in
    When the user clicks View Statement
    Then the last 10 transactions should be displayed
    And a screenshot of the last 10 transactions is captured
