Feature: User Login
  As a user
  I want to log in to the application
  So that I can access my account

  Scenario: Successful login with valid credentials
    Given I navigate to the login page
    When I enter username "student"
    And I enter password "Password123"
    And I click the login button
    Then I should see the dashboard
    And I should see the success message "Congratulations"

  Scenario: Login fails with invalid credentials
    Given I navigate to the login page
    When I enter username "invaliduser"
    And I enter password "wrongpassword"
    And I click the login button
    Then I should see an error message
    And I should remain on the login page

  Scenario: Login fails with empty fields
    Given I navigate to the login page
    When I click the login button without entering credentials
    Then I should see a validation error
