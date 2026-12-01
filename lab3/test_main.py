import pytest

from lab3.main import receive, issue, remaining, below_threshold, total_units


def test_receive_new_sku_happy_path():
    stock = {}
    receive(stock, "A1", "Apple", 10)
    assert stock == {"A1": {"name": "Apple", "qty": 10}}


def test_receive_existing_sku_adds_qty():
    stock = {"A1": {"name": "Apple", "qty": 10}}
    receive(stock, "A1", "Apple", 5)
    assert stock["A1"]["qty"] == 15


def test_receive_zero_qty_raises_value_error():
    stock = {}
    with pytest.raises(ValueError):
        receive(stock, "A1", "Apple", 0)


def test_receive_negative_qty_raises_value_error():
    stock = {}
    with pytest.raises(ValueError):
        receive(stock, "A1", "Apple", -3)


def test_issue_partial_qty_happy_path():
    stock = {"A1": {"name": "Apple", "qty": 10}}
    issue(stock, "A1", 4)
    assert stock["A1"]["qty"] == 6


def test_issue_full_qty_leaves_zero():
    stock = {"A1": {"name": "Apple", "qty": 7}}
    issue(stock, "A1", 7)
    assert stock["A1"]["qty"] == 0


def test_issue_zero_qty_raises_value_error():
    stock = {"A1": {"name": "Apple", "qty": 10}}
    with pytest.raises(ValueError):
        issue(stock, "A1", 0)


def test_issue_negative_qty_raises_value_error():
    stock = {"A1": {"name": "Apple", "qty": 10}}
    with pytest.raises(ValueError):
        issue(stock, "A1", -1)


def test_issue_unknown_sku_raises_key_error():
    stock = {}
    with pytest.raises(KeyError):
        issue(stock, "MISSING", 1)


def test_issue_not_enough_stock_raises_value_error():
    stock = {"A1": {"name": "Apple", "qty": 2}}
    with pytest.raises(ValueError):
        issue(stock, "A1", 3)


def test_remaining_happy_path():
    stock = {"A1": {"name": "Apple", "qty": 4}}
    assert remaining(stock, "A1") == 4


def test_remaining_empty_stock_returns_zero_after_full_issue():
    stock = {"A1": {"name": "Apple", "qty": 5}}
    issue(stock, "A1", 5)
    assert remaining(stock, "A1") == 0


def test_remaining_unknown_sku_raises_key_error():
    stock = {}
    with pytest.raises(KeyError):
        remaining(stock, "MISSING")


def test_below_threshold_happy_path():
    stock = {
        "A1": {"name": "Apple", "qty": 2},
        "B2": {"name": "Banana", "qty": 8},
    }
    assert below_threshold(stock, 5) == ["A1"]


def test_below_threshold_excludes_exact_match():
    stock = {"A1": {"name": "Apple", "qty": 5}}
    assert below_threshold(stock, 5) == []


def test_below_threshold_sorted_result():
    stock = {
        "C3": {"name": "Cherry", "qty": 1},
        "A1": {"name": "Apple", "qty": 2},
        "B2": {"name": "Banana", "qty": 0},
    }
    assert below_threshold(stock, 3) == ["A1", "B2", "C3"]


def test_below_threshold_empty_stock():
    assert below_threshold({}, 10) == []


def test_below_threshold_zero_qty_threshold():
    stock = {"A1": {"name": "Apple", "qty": 0}}
    assert below_threshold(stock, 0) == []


def test_total_units_happy_path():
    stock = {
        "A1": {"name": "Apple", "qty": 3},
        "B2": {"name": "Banana", "qty": 4},
    }
    assert total_units(stock) == 7


def test_total_units_empty_stock_is_zero():
    assert total_units({}) == 0


def test_total_units_zero_qty_items():
    stock = {"A1": {"name": "Apple", "qty": 0}}
    assert total_units(stock) == 0


def test_full_cycle_integration():
    stock = {}
    receive(stock, "A1", "Apple", 10)
    receive(stock, "B2", "Banana", 3)
    receive(stock, "A1", "Apple", 5)
    assert remaining(stock, "A1") == 15
    issue(stock, "A1", 13)
    assert remaining(stock, "A1") == 2
    assert below_threshold(stock, 4) == ["A1", "B2"]
    assert total_units(stock) == 5
    issue(stock, "B2", 3)
    assert below_threshold(stock, 4) == ["A1", "B2"]
    assert total_units(stock) == 2
