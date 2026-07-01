import json
import os
import re
from collections import Counter
import pytest

def test_report_file_exists():
    """Success Criterion 5: Write a JSON report to /app/report.json"""
    assert os.path.exists("/app/report.json"), "Report file not found at /app/report.json"

def test_report_has_required_keys():
    """Success Criterion 5: Report must have total_requests, unique_ips, and top_path keys"""
    with open("/app/report.json") as f:
        data = json.load(f)
    
    required_keys = {"total_requests", "unique_ips", "top_path"}
    assert required_keys.issubset(set(data.keys())), f"Missing required keys: {required_keys - set(data.keys())}"
    
    assert isinstance(data["total_requests"], int), "total_requests must be an integer"
    assert isinstance(data["unique_ips"], int), "unique_ips must be an integer"
    assert isinstance(data["top_path"], str), "top_path must be a string"

def test_total_requests_correct():
    """Success Criterion 2: Count the total number of requests"""
    with open("/app/access.log") as f:
        expected_total = sum(1 for line in f if line.strip())
    
    with open("/app/report.json") as f:
        data = json.load(f)
    
    assert data["total_requests"] == expected_total, \
        f"Expected {expected_total} requests, got {data['total_requests']}"

def test_unique_ips_correct():
    """Success Criterion 3: Count the number of unique IP addresses"""
    with open("/app/access.log") as f:
        ips = {line.split()[0] for line in f if line.strip()}
        expected_unique = len(ips)
    
    with open("/app/report.json") as f:
        data = json.load(f)
    
    assert data["unique_ips"] == expected_unique, \
        f"Expected {expected_unique} unique IPs, got {data['unique_ips']}"

def test_top_path_correct():
    """Success Criterion 4: Identify the most frequently requested path"""
    with open("/app/access.log") as f:
        path_counter = Counter()
        for line in f:
            if not line.strip():
                continue
            m = re.search(r"(GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ", line)
            if m:
                path = m.group(2)
                path_counter[path] += 1
        
        expected_top = path_counter.most_common(1)[0][0] if path_counter else ""
    
    with open("/app/report.json") as f:
        data = json.load(f)
    
    assert data["top_path"] == expected_top, \
        f"Expected top path '{expected_top}', got '{data['top_path']}'"