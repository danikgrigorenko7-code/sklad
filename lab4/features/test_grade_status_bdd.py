from pytest_bdd import scenario


@scenario('grade_status.feature', 'Student receives fail for score below 40')
def test_student_receives_fail_for_score_below_40():
    pass


@scenario('grade_status.feature', 'Student receives pass for score between 40 and 69')
def test_student_receives_pass_for_score_between_40_and_69():
    pass


@scenario('grade_status.feature', 'Student receives excellent for score of 70 or higher')
def test_student_receives_excellent_for_score_of_70_or_higher():
    pass


@scenario('grade_status.feature', 'Invalid score raises an error')
def test_invalid_score_raises_an_error():
    pass


@scenario('retake.feature', 'Student can retake after failing with attempts remaining')
def test_student_can_retake_after_failing_with_attempts_remaining():
    pass


@scenario('retake.feature', 'Student cannot retake a passing grade')
def test_student_cannot_retake_a_passing_grade():
    pass


@scenario('retake.feature', 'Student cannot retake when attempts are exhausted')
def test_student_cannot_retake_when_attempts_are_exhausted():
    pass
