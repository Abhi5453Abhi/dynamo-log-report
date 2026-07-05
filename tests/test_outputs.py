import json
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")


@pytest.fixture(scope="module")
def report():
    """Load the report once for all value assertions."""
    assert REPORT_PATH.exists(), f"no report at {REPORT_PATH}"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_shape():
    """Criterion 1: a JSON object is written to /app/report.json containing the
    three fields total_requests, unique_ips, and top_path."""
    assert REPORT_PATH.exists(), f"no report at {REPORT_PATH}"
    with REPORT_PATH.open() as f:
        data = json.load(f)  # fails if the file is not valid JSON
    assert isinstance(data, dict), "report.json must be a JSON object"
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in data, f"missing required field: {key}"


def test_total_requests(report):
    """Criterion 2: total_requests equals the number of requests in the log (6)."""
    assert report["total_requests"] == 6


def test_unique_ips(report):
    """Criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    assert report["unique_ips"] == 3


def test_top_path(report):
    """Criterion 4: top_path is the most frequently requested path (/index.html)."""
    assert report["top_path"] == "/index.html"
