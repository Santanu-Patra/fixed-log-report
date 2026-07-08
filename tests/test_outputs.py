from collections import Counter
from pathlib import Path
import json
import re

REPORT = Path('/app/report.json')
LOG = Path('/app/access.log')
EXPECTED_KEYS = {'total_requests', 'unique_ips', 'top_path'}


def _expected_values():
    total = 0
    ips = set()
    paths = Counter()
    for line in LOG.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


def test_report_file_exists():
    """Success criterion: write the report to /app/report.json."""
    assert REPORT.exists(), 'report.json was not created'


def test_report_has_exact_fields():
    """Success criterion: the report contains exactly the required JSON fields."""
    data = json.loads(REPORT.read_text())
    assert set(data.keys()) == EXPECTED_KEYS, f'unexpected keys: {sorted(data.keys())}'


def test_total_requests_matches_log():
    """Success criterion: total_requests equals the number of non-empty log lines."""
    data = json.loads(REPORT.read_text())
    expected_total, _, _ = _expected_values()
    assert data['total_requests'] == expected_total


def test_unique_ips_matches_log():
    """Success criterion: unique_ips equals the number of distinct client IP addresses."""
    data = json.loads(REPORT.read_text())
    _, expected_unique_ips, _ = _expected_values()
    assert data['unique_ips'] == expected_unique_ips


def test_top_path_matches_log():
    """Success criterion: top_path equals the most frequently requested path in the log."""
    data = json.loads(REPORT.read_text())
    _, _, expected_top_path = _expected_values()
    assert data['top_path'] == expected_top_path
