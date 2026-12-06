import pytest

from qa_assertions.collection import (
    assert_required_present,
    assert_subset,
    extra_items,
    is_subset,
    missing_required,
    no_duplicates,
    set_equal,
)


def test_missing_required_and_extra_items():
    assert missing_required(["a", "b"], ["a", "c"]) == ["b"]
    assert extra_items(["a", "b"], ["a", "x"]) == ["x"]


def test_assert_required_present_pass_and_fail():
    assert_required_present(["a", "b"], ["a", "b", "c"])
    with pytest.raises(AssertionError):
        assert_required_present(["a", "d"], ["a", "b"])


def test_subset_checks():
    assert is_subset(["a"], ["a", "b"])
    assert_subset(["a"], ["a", "b"])
    with pytest.raises(AssertionError):
        assert_subset(["a", "x"], ["a", "b"])


def test_set_equal_ignores_order():
    set_equal(["a", "b"], ["b", "a"])
    with pytest.raises(AssertionError):
        set_equal(["a", "b"], ["a"])


def test_no_duplicates():
    no_duplicates(["a", "b", "c"])
    with pytest.raises(AssertionError):
        no_duplicates(["a", "b", "a"])
