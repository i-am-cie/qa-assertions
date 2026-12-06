import pytest

from qa_assertions.numeric import (
    almost_equal,
    compare,
    in_range,
    is_non_negative,
    is_positive,
)


def test_compare_all_comparators_pass():
    compare(1, "==", 1)
    compare(1, "!=", 2)
    compare(1, "<", 2)
    compare(2, "<=", 2)
    compare(3, ">", 2)
    compare(2, ">=", 2)


def test_compare_failure_raises():
    with pytest.raises(AssertionError):
        compare(1, ">", 2)


def test_compare_unsupported_operator_raises_value_error():
    with pytest.raises(ValueError):
        compare(1, "=", 2)


def test_in_range_closed_interval_includes_bounds():
    in_range(0, 0, 10)
    in_range(10, 0, 10)
    in_range(5, 0, 10)


def test_in_range_outside_raises():
    with pytest.raises(AssertionError):
        in_range(-1, 0, 10)
    with pytest.raises(AssertionError):
        in_range(11, 0, 10)


def test_in_range_open_interval_excludes_bounds():
    in_range(5, 0, 10, inclusive=False)
    with pytest.raises(AssertionError):
        in_range(0, 0, 10, inclusive=False)


def test_almost_equal_pass_and_fail():
    almost_equal(1.0, 1.0 + 1e-12)
    with pytest.raises(AssertionError):
        almost_equal(1.0, 2.0)


def test_is_positive_and_non_negative():
    is_positive(1)
    is_non_negative(0)
    with pytest.raises(AssertionError):
        is_positive(0)
    with pytest.raises(AssertionError):
        is_non_negative(-1)
