import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

EXPECTED_REPORT = {
    "total_requests": 6,
    "unique_ips": 3,
    "path_counts": {
        "/about.html": 2,
        "/api/login": 1,
        "/index.html": 3,
    },
    "status_counts": {
        "200": 5,
        "401": 1,
    },
    "top_path": "/index.html",
}


def load_report():
    assert REPORT_PATH.exists(), "expected /app/report.json to exist"
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def test_report_schema_is_exact():
    """Verifies the report JSON contains exactly the required output keys."""
    report = load_report()
    assert set(report) == set(EXPECTED_REPORT), f"unexpected report keys: {sorted(report)}"


def test_report_values_match_access_log():
    """Verifies every reported aggregate value matches /app/access.log."""
    report = load_report()
    assert report == EXPECTED_REPORT


def test_report_uses_json_objects_for_counts():
    """Verifies path_counts and status_counts are JSON objects with integer counts."""
    report = load_report()
    assert isinstance(report["path_counts"], dict)
    assert isinstance(report["status_counts"], dict)
    assert all(isinstance(value, int) for value in report["path_counts"].values())
    assert all(isinstance(value, int) for value in report["status_counts"].values())