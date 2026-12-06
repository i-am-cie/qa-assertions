import pytest

from qa_assertions.mapping import get_path, has_keys, value_type


def test_has_keys_pass_and_fail():
    has_keys({"a": 1, "b": 2}, ["a", "b"])
    with pytest.raises(AssertionError):
        has_keys({"a": 1}, ["a", "b"])


def test_get_path_nested_and_default():
    data = {"user": {"name": "cie", "tags": ["qa"]}}
    assert get_path(data, "user.name") == "cie"
    assert get_path(data, ["user", "tags"]) == ["qa"]
    assert get_path(data, "user.age", default=None) is None
    assert get_path(data, "missing.deep", default="x") == "x"


def test_value_type_pass_and_fail():
    value = value_type({"age": 20}, "age", int)
    assert value == 20
    with pytest.raises(AssertionError):
        value_type({"age": "20"}, "age", int)
    with pytest.raises(AssertionError):
        value_type({}, "age", int)
