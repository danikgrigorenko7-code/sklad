Feature: Retake eligibility

    Scenario: Student can retake after failing with attempts remaining
        Given a failed score of 30 with 1 attempts used out of 3
        When the retake eligibility is checked
        Then the retake is allowed

    Scenario: Student cannot retake a passing grade
        Given a failed score of 55 with 0 attempts used out of 3
        When the retake eligibility is checked
        Then the retake is not allowed

    Scenario: Student cannot retake when attempts are exhausted
        Given a failed score of 20 with 3 attempts used out of 3
        When the retake eligibility is checked
        Then the retake is not allowed
