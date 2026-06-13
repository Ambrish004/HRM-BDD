Feature: OrangeHRM Login
  As a user of OrangeHRM
  I want to be able to log in to the application
  So that I can access my dashboard

  Scenario Outline: Successful login with valid credentials
    Given the user is on the OrangeHRM login page
    When the user enters username "<username>" and password "<password>"
    Then the user should be redirected to the dashboard

    Examples:
      | username | password |
      | Admin    | admin123 |

  Scenario Outline: Failed login with invalid credentials
    Given the user is on the OrangeHRM login page
    When the user enters username "<username>" and password "<password>"
    Then the user should see an error message "Invalid credentials"

    Examples:
      | username | password |
      | Admin    | wrongpwd |
      | wrongusr | admin123 |
      | wrongur  | admin123 |


      