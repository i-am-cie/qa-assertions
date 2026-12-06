"""Batch check collection and summary for QA assertions."""

from dataclasses import dataclass
from typing import Callable, List, Sequence, Tuple


@dataclass
class CheckResult:
    """Outcome of a single named check."""

    __test__ = False

    name: str
    ok: bool
    detail: str = ""


def run_checks(checks: Sequence[Tuple[str, Callable[[], None]]]) -> List[CheckResult]:
    """Run each ``(name, callable)`` pair, capturing failures instead of raising.

    A check passes when its callable returns normally; any ``AssertionError``
    or other exception is recorded as a failed result.
    """
    results: List[CheckResult] = []
    for name, func in checks:
        try:
            func()
            results.append(CheckResult(name=name, ok=True, detail=""))
        except AssertionError as exc:
            results.append(CheckResult(name=name, ok=False, detail=str(exc)))
        except Exception as exc:  # noqa: BLE001 - recorded as a failure
            results.append(
                CheckResult(
                    name=name,
                    ok=False,
                    detail=f"{type(exc).__name__}: {exc}",
                )
            )
    return results


def all_passed(results: Sequence[CheckResult]) -> bool:
    """Return ``True`` if every result passed."""
    return all(result.ok for result in results)


def summarize(results: Sequence[CheckResult]) -> dict:
    """Return total / passed / failed counts."""
    total = len(results)
    passed = sum(1 for result in results if result.ok)
    return {"total": total, "passed": passed, "failed": total - passed}


def render_markdown(results: Sequence[CheckResult]) -> str:
    """Render a Markdown summary with the failing checks listed."""
    stats = summarize(results)
    lines = [
        "# Check Summary",
        "",
        f"- Total: {stats['total']}",
        f"- Passed: {stats['passed']}",
        f"- Failed: {stats['failed']}",
        "",
    ]
    failures = [r for r in results if not r.ok]
    if not failures:
        lines.append("All checks passed.")
        return "\n".join(lines)

    lines.append("## Failed checks")
    lines.append("")
    for result in failures:
        lines.append(f"- **{result.name}** — {result.detail}")
    return "\n".join(lines)
