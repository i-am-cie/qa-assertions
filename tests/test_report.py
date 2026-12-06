from qa_assertions.report import (
    all_passed,
    render_markdown,
    run_checks,
    summarize,
)


def _ok():
    return None


def _assert_fails():
    raise AssertionError("boom")


def _other_error():
    raise ValueError("bad")


def test_run_checks_records_pass_and_failure():
    results = run_checks(
        [("ok", _ok), ("boom", _assert_fails), ("other", _other_error)]
    )
    assert len(results) == 3
    assert results[0].ok is True
    assert results[1].ok is False
    assert "boom" in results[1].detail
    assert results[2].ok is False
    assert "ValueError" in results[2].detail


def test_all_passed_and_summarize():
    results = run_checks([("a", _ok), ("b", _ok)])
    assert all_passed(results) is True
    assert summarize(results) == {"total": 2, "passed": 2, "failed": 0}

    mixed = run_checks([("a", _ok), ("b", _assert_fails)])
    assert all_passed(mixed) is False
    assert summarize(mixed) == {"total": 2, "passed": 1, "failed": 1}


def test_render_markdown_lists_failures_and_passes():
    mixed = run_checks([("a", _ok), ("b", _assert_fails)])
    md = render_markdown(mixed)
    assert "Failed: 1" in md
    assert "**b**" in md

    ok_only = run_checks([("a", _ok)])
    assert "All checks passed." in render_markdown(ok_only)
