import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from lab4.main import can_retake, grade_status


def test_grade_status_fail_low_score():
    assert grade_status(25) == "fail"


def test_grade_status_pass_mid_range():
    assert grade_status(55) == "pass"


def test_grade_status_excellent_high_range():
    assert grade_status(85) == "excellent"


def test_grade_status_boundary_zero():
    assert grade_status(0) == "fail"


def test_grade_status_boundary_just_below_fail_limit():
    assert grade_status(39.99) == "fail"


def test_grade_status_boundary_fail_to_pass():
    assert grade_status(40) == "pass"


def test_grade_status_boundary_just_below_pass_limit():
    assert grade_status(69.99) == "pass"


def test_grade_status_boundary_pass_to_excellent():
    assert grade_status(70) == "excellent"


def test_grade_status_boundary_hundred():
    assert grade_status(100) == "excellent"


def test_grade_status_negative_score_raises_value_error():
    with pytest.raises(ValueError):
        grade_status(-1)


def test_grade_status_above_hundred_raises_value_error():
    with pytest.raises(ValueError):
        grade_status(101)


def test_can_retake_fail_with_remaining_attempts():
    assert can_retake(30, 1) is True


def test_can_retake_fail_with_zero_attempts():
    assert can_retake(20, 0) is True


def test_can_retake_fail_with_last_attempt_available():
    assert can_retake(10, 2) is True


def test_can_retake_pass_status_returns_false():
    assert can_retake(55, 0) is False


def test_can_retake_excellent_status_returns_false():
    assert can_retake(90, 0) is False


def test_can_retake_fail_with_attempts_equal_max():
    assert can_retake(30, 3) is False


def test_can_retake_fail_with_attempts_above_max():
    assert can_retake(30, 5) is False


def test_can_retake_custom_max_attempts_boundary():
    assert can_retake(30, 1, max_attempts=2) is True
    assert can_retake(30, 2, max_attempts=2) is False


def test_can_retake_invalid_score_raises_value_error():
    with pytest.raises(ValueError):
        can_retake(-5, 0)
