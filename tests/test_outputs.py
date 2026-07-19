import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_exists_and_valid_json():
    """Success criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "report.json was not created at /app/report.json"
    _load_report()


def test_total_requests_correct():
    """Success criterion 2: total_requests equals the number of non-empty log lines."""
    data = _load_report()
    assert data["total_requests"] == 6


def test_unique_ips_correct():
    """Success criterion 3: unique_ips equals the number of distinct client IPs."""
    data = _load_report()
    assert data["unique_ips"] == 3


def test_top_path_correct():
    """Success criterion 4: top_path equals the most frequently requested path."""
    data = _load_report()
    assert data["top_path"] == "/index.html"