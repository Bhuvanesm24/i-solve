@login @regression
Feature: Login with invalid credentials
  Background:
    Given the user is on the login page

  @invalid_login
  Scenario Outline: Error popup shown for invalid login
    When the user logs in with username "<username>" and password "<password>"
    Then an error popup with message "<expected_error>" should be displayed
    And the user closes the error popup

    Examples:
      | username      | password   | expected_error                                                                                                                      |
      | wrongUser     | Bhuvan@123 | Your user ID has been disabled. You can unlock your user ID by generating your password online. Select 'Get Password' option below. |
      | bhuvanes12324 | Wrong@123  | The login credentials which you have entered are invalid. Please check the details and try again.                                   |
      | testuser      | Test@123   | Your user ID has been disabled. You can unlock your user ID by generating your password online. Select 'Get Password' option below. |
