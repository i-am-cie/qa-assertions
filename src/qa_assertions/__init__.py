"""Offline deterministic assertion helpers for QA.

Pure Python stdlib, no third-party runtime dependencies.
"""

from . import collection, mapping, numeric, report, text
from .report import (
    CheckResult,
    all_passed,
    render_markdown,
    run_checks,
    summarize,
)

__version__ = "0.1.0"

__all__ = [
    "collection",
    "mapping",
    "numeric",
    "text",
    "report",
    "CheckResult",
    "all_passed",
    "render_markdown",
    "run_checks",
    "summarize",
    "__version__",
]
