import pytest

from qa_assertions.text import (
    contains,
    ends_with,
    has_length,
    is_nonempty,
    matches,
    starts_with,
)


def test_contains_pass_and_fail():
    contains("hello world", "world")
    with pytest.raises(AssertionError):
        contains("hello", "world")


def test_starts_and_ends_with():
    starts_with("https://example.com", "https://")
    ends_with("report.pdf", ".pdf")
    with pytest.raises(AssertionError):
        starts_with("ftp://x", "https://")


def test_matches_full_pattern():
    matches("abc123", r"[a-z]+[0-9]+")
    with pytest.raises(AssertionError):
        matches("abc", r"[0-9]+")


def test_has_length_bounds():
    has_length("abc", min=1, max=5)
    with pytest.raises(AssertionError):
        has_length("abc", min=4)
    with pytest.raises(AssertionError):
        has_length("abc", max=2)


def test_is_nonempty():
    is_nonempty("ok")
    with pytest.raises(AssertionError):
        is_nonempty("   ")
    with pytest.raises(AssertionError):
        is_nonempty(None)
