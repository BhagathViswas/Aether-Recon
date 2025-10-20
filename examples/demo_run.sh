#!/usr/bin/env bash
set -euo pipefail
python -m aetherrecon.cli --target example.com --out sample_report.json --fast
cat sample_report.json
