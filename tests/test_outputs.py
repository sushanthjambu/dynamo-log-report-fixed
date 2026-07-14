import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def test_report_schema():
    """Success criterion 1: the report is a JSON object with exactly the required keys."""
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Success criterion 2: total_requests counts all nonempty log requests."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3: unique_ips counts distinct client IP addresses."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested URL path."""
    assert load_report()["top_path"] == "/index.html"
