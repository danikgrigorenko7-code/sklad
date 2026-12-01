def grade_status(score: float) -> str:
    if score < 0 or score > 100:
        raise ValueError("score must be in [0, 100]")
    if score < 40:
        return "fail"
    if score < 70:
        return "pass"
    return "excellent"


def can_retake(score: float, attempts: int, max_attempts: int = 3) -> bool:
    if grade_status(score) != "fail":
        return False
    return attempts < max_attempts
