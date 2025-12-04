@view_statement @detailed_statement @regression
Feature: Download Detailed Statement and Raise Service Request

  Background:
    Given the user is on the login page

  Scenario: Raise service request for detailed statement
    And the user is logged in
    When the user clicks View Statement
    And the user opens the Detailed Statement section
    And the user clicks Send Over e-mail
    And the user submits the Detailed Statement request
    Then the service request number should be captured and screenshot saved
