"""Numeric checks for QA assertions.

All check functions raise ``AssertionError`` with a descriptive message on
failure. Pure Python stdlib, no third-party dependencies.
"""

import math

_COMPARATORS = {
    "==": lambda a, b: a == b,
    "!=": lambda a, b: a != b,
    "<": lambda a, b: a < b,
    "<=": lambda a, b: a <= b,
    ">": lambda a, b: a > b,
    ">=": lambda a, b: a >= b,
}


def compare(a, operator, b):
    """Compare ``a`` and ``b`` with one of ==, !=, <, <=, >, >=.

    Raises:
        ValueError: if ``operator`` is not a supported comparator.
        AssertionError: if the comparison evaluates to false.
    """
    if operator not in _COMPARATORS:
        raise ValueError(
            f"unsupported operator {operator!r}; "
            f"expected one of {sorted(_COMPARATORS)}"
        )
    if not _COMPARATORS[operator](a, b):
        raise AssertionError(f"expected {a!r} {operator} {b!r}")


def in_range(value, low, high, *, inclusive=True):
    """Assert ``low <= value <= high`` (or the open interval if ``inclusive``)."""
    if inclusive:
        ok = low <= value <= high
        desc = f"in [{low}, {high}]"
    else:
        ok = low < value < high
        desc = f"in open interval ({low}, {high})"
    if not ok:
        raise AssertionError(f"expected {value!r} {desc}")


def almost_equal(a, b, *, rel_tol=1e-9, abs_tol=0.0):
    """Assert ``a`` and ``b`` are approximately equal (``math.isclose``)."""
    if not math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol):
        raise AssertionError(
            f"expected {a!r} ≈ {b!r} (rel_tol={rel_tol}, abs_tol={abs_tol})"
        )


def is_positive(value):
    """Assert ``value > 0``."""
    if not value > 0:
        raise AssertionError(f"expected {value!r} to be positive")


def is_non_negative(value):
    """Assert ``value >= 0``."""
    if not value >= 0:
        raise AssertionError(f"expected {value!r} to be non-negative")
