Feature: Grade status calculation

    Scenario: Student receives fail for score below 40
        Given a student score of 25
        When the grade status is calculated
        Then the grade status is "fail"

    Scenario: Student receives pass for score between 40 and 69
        Given a student score of 55
        When the grade status is calculated
        Then the grade status is "pass"

    Scenario: Student receives excellent for score of 70 or higher
        Given a student score of 85
        When the grade status is calculated
        Then the grade status is "excellent"

    Scenario: Invalid score raises an error
        Given a student score of 150
        When the grade status is calculated
        Then a ValueError is raised
