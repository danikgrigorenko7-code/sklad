import pytest

from lab6.main import bmi, bmi_category


def test_bmi_typical_case():
    assert round(bmi(70, 1.75), 2) == 22.86


def test_bmi_exact_value():
    assert bmi(70, 1.75) == pytest.approx(70 / (1.75 ** 2))


def test_bmi_minimum_weight_and_height():
    assert bmi(0.1, 0.1) == pytest.approx(10.0)


def test_bmi_height_one_returns_weight():
    assert bmi(50, 1.0) == pytest.approx(50.0)


def test_bmi_zero_weight_raises_value_error():
    with pytest.raises(ValueError):
        bmi(0, 1.75)


def test_bmi_negative_weight_raises_value_error():
    with pytest.raises(ValueError):
        bmi(-10, 1.75)


def test_bmi_zero_height_raises_value_error():
    with pytest.raises(ValueError):
        bmi(70, 0)


def test_bmi_negative_height_raises_value_error():
    with pytest.raises(ValueError):
        bmi(70, -1.0)


def test_bmi_category_underweight():
    assert bmi_category(50, 1.75) == "underweight"


def test_bmi_category_normal():
    assert bmi_category(70, 1.75) == "normal"


def test_bmi_category_overweight():
    assert bmi_category(85, 1.75) == "overweight"


def test_bmi_category_obesity():
    assert bmi_category(100, 1.75) == "obesity"


def test_bmi_category_boundary_underweight_18_5():
    assert bmi_category(56.65625, 1.75) == "normal"


def test_bmi_category_boundary_below_18_5_is_underweight():
    assert bmi_category(56.0, 1.75) == "underweight"


def test_bmi_category_boundary_normal_25():
    assert bmi_category(76.5625, 1.75) == "overweight"


def test_bmi_category_boundary_below_25_is_normal():
    assert bmi_category(76.0, 1.75) == "normal"


def test_bmi_category_boundary_overweight_30():
    assert bmi_category(91.875, 1.75) == "obesity"


def test_bmi_category_boundary_below_30_is_overweight():
    assert bmi_category(91.0, 1.75) == "overweight"


def test_bmi_category_invalid_weight_raises_value_error():
    with pytest.raises(ValueError):
        bmi_category(-5, 1.75)


def test_bmi_category_invalid_height_raises_value_error():
    with pytest.raises(ValueError):
        bmi_category(70, 0)
