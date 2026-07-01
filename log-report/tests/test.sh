#!/bin/bash
set -euo pipefail

pytest /tests/test_outputs.py --json-report --json-report-file=/logs/verifier/ctrf.json --json-report-omit=logs
echo $? > /logs/verifier/reward.txt