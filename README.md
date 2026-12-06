# qa-assertions

Offline, deterministic assertion helpers for QA work. Pure Python standard
library — no database, no API keys, no third-party runtime dependency.

Part of the QA helper toolkit:

- [qa-data-factory](https://github.com/i-am-cie/qa-data-factory) — test data, validators, boundary values, masking
- [qa-coverage-matrix](https://github.com/i-am-cie/qa-coverage-matrix) — requirement-to-case coverage
- [qa-bug-tracker](https://github.com/i-am-cie/qa-bug-tracker) — defect ledger, state machine, duplicates, aggregation
- [qa-report-parser](https://github.com/i-am-cie/qa-report-parser) — JUnit/pytest report parsing
- **qa-assertions** — reusable numeric / text / collection / mapping checks and batch check collection

## Features

- **Numeric checks** — closed/open intervals, near-equality (`math.isclose`), positive / non-negative, six comparison operators.
- **Text checks** — substring, prefix, suffix, full regex match, length bounds, non-empty after trim.
- **Collection checks** — required items present, subset, set equality ignoring order, duplicate detection; pure helpers for missing/extra items.
- **Mapping checks** — required keys, nested dot-path lookup with default, value type assertion.
- **Batch collection** — `run_checks` executes named checks without aborting on the first failure, captures `AssertionError` and other exceptions, then summarizes and renders Markdown.

## Install

No install required for use: add `src/` to `PYTHONPATH`, or install in editable mode.

```bash
pip install -r requirements-dev.txt   # pytest only, for tests
```

## Quick start

```python
from qa_assertions import numeric, text, collection, mapping, report

numeric.in_range(95, 0, 100)
text.contains("order-123.pdf", "order-")
collection.assert_required_present(["status", "total"], body)
age = mapping.value_type(body, "age", int)

results = report.run_checks([
    ("status ok", lambda: text.contains(body["status"], "paid")),
    ("age in range", lambda: numeric.in_range(age, 0, 120)),
])
print(report.render_markdown(results))
```

## Layout

```
src/qa_assertions/
  numeric.py    # interval, near-equality, sign, comparators
  text.py       # substring, prefix/suffix, regex, length, non-empty
  collection.py # required/subset/equality/duplicates, missing/extra helpers
  mapping.py    # keys, nested path, value type
  report.py     # CheckResult, run_checks, summarize, Markdown renderer
tests/
  test_numeric.py
  test_text.py
  test_collection.py
  test_mapping.py
  test_report.py
```

## Tests

```bash
pytest tests/ -q
```

CI runs the same suite on push and pull request to `main` (Ubuntu, Python 3.12).

## License

MIT © 2026 cie
