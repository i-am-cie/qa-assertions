"""Text checks for QA assertions.

All check functions raise ``AssertionError`` on failure. Inputs are coerced to
``str`` before inspection so numeric / None-like values produce readable
messages instead of type errors.
"""

import re


def _as_str(text):
    if text is None:
        raise AssertionError("expected a non-null text value")
    return str(text)


def contains(text, substring):
    """Assert ``substring`` appears in ``text``."""
    text = _as_str(text)
    if substring not in text:
        raise AssertionError(f"expected {text!r} to contain {substring!r}")


def starts_with(text, prefix):
    """Assert ``text`` starts with ``prefix``."""
    text = _as_str(text)
    if not text.startswith(prefix):
        raise AssertionError(f"expected {text!r} to start with {prefix!r}")


def ends_with(text, suffix):
    """Assert ``text`` ends with ``suffix``."""
    text = _as_str(text)
    if not text.endswith(suffix):
        raise AssertionError(f"expected {text!r} to end with {suffix!r}")


def matches(text, pattern):
    """Assert ``text`` fully matches regex ``pattern`` (``re.fullmatch``)."""
    text = _as_str(text)
    if re.fullmatch(pattern, text) is None:
        raise AssertionError(f"expected {text!r} to match pattern {pattern!r}")


def has_length(text, min=None, max=None):
    """Assert ``len(text)`` within ``[min, max]`` (either bound optional)."""
    text = _as_str(text)
    length = len(text)
    if min is not None and length < min:
        raise AssertionError(f"expected length >= {min}, got {length}")
    if max is not None and length > max:
        raise AssertionError(f"expected length <= {max}, got {length}")


def is_nonempty(text):
    """Assert ``text`` is not empty after stripping whitespace."""
    text = _as_str(text)
    if not text.strip():
        raise AssertionError("expected a non-empty, non-whitespace text")
