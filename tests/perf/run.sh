#!/bin/bash
# tests/perf/run.sh chromium|webkit : builds test.html and times it
set -e; cd "$(dirname "$0")/../.."; mkdir -p perf-out
python3 tools/make_test.py
node tests/perf/bench.mjs test.html perf-out/now.json "$1" "$(cat tests/perf/only.txt 2>/dev/null)"
