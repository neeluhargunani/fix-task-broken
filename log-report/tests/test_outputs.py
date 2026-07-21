import json
from pathlib import Path


def test_total_requests():
    """Success criterion 1: report.json contains the exact total request count."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["total_requests"] == 6


def test_unique_ips():
    """Success criterion 2: report.json contains the exact unique IP count."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: report.json contains the most frequently requested path."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == "/index.html"
