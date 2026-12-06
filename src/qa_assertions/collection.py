"""Collection checks for QA assertions."""

from collections import Counter


def missing_required(required, actual):
    """Return the ``required`` items absent from ``actual`` (order preserved)."""
    actual_set = set(actual)
    return [item for item in required if item not in actual_set]


def extra_items(allowed, actual):
    """Return the ``actual`` items not present in ``allowed`` (order preserved)."""
    allowed_set = set(allowed)
    return [item for item in actual if item not in allowed_set]


def assert_required_present(required, actual):
    """Assert every item in ``required`` appears in ``actual``."""
    missing = missing_required(required, actual)
    if missing:
        raise AssertionError(f"missing required items: {missing!r}")


def is_subset(sub, sup):
    """Return ``True`` if every item of ``sub`` is in ``sup``."""
    return set(sub).issubset(set(sup))


def assert_subset(sub, sup):
    """Assert ``sub`` is a subset of ``sup``."""
    if not is_subset(sub, sup):
        raise AssertionError(f"{list(sub)!r} is not a subset of {list(sup)!r}")


def set_equal(a, b):
    """Assert the two sequences contain the same items (ignoring order/dup)."""
    if set(a) != set(b):
        raise AssertionError(f"sets differ: {list(a)!r} != {list(b)!r}")


def no_duplicates(seq):
    """Assert ``seq`` has no duplicate items."""
    counts = Counter(seq)
    dupes = [item for item, n in counts.items() if n > 1]
    if dupes:
        raise AssertionError(f"duplicate items: {dupes!r}")
