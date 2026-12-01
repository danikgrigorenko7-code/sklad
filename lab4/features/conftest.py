import sys
from pathlib import Path

import pytest
from pytest_bdd import given, parsers, then, when

LAB4_DIR = Path(__file__).resolve().parents[1]
if str(LAB4_DIR) not in sys.path:
    sys.path.insert(0, str(LAB4_DIR))

from lab4.main import can_retake, grade_status


@given(parsers.parse("a student score of {score:d}"), target_fixture="context")
def student_score(score):
    return {"score": score}


@when("the grade status is calculated")
def calculate_grade_status(context):
    try:
        context["status"] = grade_status(context["score"])
        context["error"] = None
    except ValueError as exc:
        context["status"] = None
        context["error"] = exc


@then(parsers.parse('the grade status is "{expected}"'))
def check_grade_status(context, expected):
    assert context["error"] is None
    assert context["status"] == expected


@then("a ValueError is raised")
def check_value_error(context):
    assert isinstance(context["error"], ValueError)


@given(parsers.parse("a failed score of {score:d} with {attempts:d} attempts used out of {max_attempts:d}"), target_fixture="context")
def retake_context(score, attempts, max_attempts):
    return {"score": score, "attempts": attempts, "max_attempts": max_attempts}

@given(parsers.parse("a failed score of {score:d} with {attempts:d} attempt used out of {max_attempts:d}"), target_fixture="context")
def retake_context_singular(score, attempts, max_attempts):
    return {"score": score, "attempts": attempts, "max_attempts": max_attempts}

@when("the retake eligibility is checked")
def check_retake_eligibility(context):
    context["allowed"] = can_retake(context["score"], context["attempts"], context["max_attempts"])


@then("the retake is allowed")
def retake_is_allowed(context):
    assert context["allowed"] is True


@then("the retake is not allowed")
def retake_is_not_allowed(context):
    assert context["allowed"] is False
