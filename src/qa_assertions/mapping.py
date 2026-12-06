"""Mapping (dict) checks for QA assertions."""


def _resolve_path(path):
    if isinstance(path, str):
        return [segment for segment in path.split(".") if segment != ""]
    return list(path)


def get_path(mapping, path, default=None):
    """Fetch a nested value by dot-separated string or key list.

    Returns ``default`` if any level along the path is missing or not a mapping.
    """
    node = mapping
    for segment in _resolve_path(path):
        if not isinstance(node, dict) or segment not in node:
            return default
        node = node[segment]
    return node


def has_keys(mapping, keys):
    """Assert ``mapping`` contains every key in ``keys``."""
    missing = [key for key in keys if key not in mapping]
    if missing:
        raise AssertionError(f"missing keys: {missing!r}")


def value_type(mapping, key, expected_type):
    """Assert ``mapping[key]`` is an instance of ``expected_type``; return it."""
    if key not in mapping:
        raise AssertionError(f"key {key!r} not found in mapping")
    value = mapping[key]
    if not isinstance(value, expected_type):
        raise AssertionError(
            f"expected {key!r} to be {expected_type.__name__}, "
            f"got {type(value).__name__}"
        )
    return value
