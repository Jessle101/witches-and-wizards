#!/bin/bash
# tests/perf/run.sh engine scenes ref [ref...] : builds test.html for each version and times them one after the other on the same machine
set -e; cd "$(dirname "$0")/../.."; mkdir -p perf-out; E=$1; S=$2; shift 2
cp tools/make_test.py /tmp/make_test.py
for r in "$@"; do
  d=/tmp/build-${r//\//_}; mkdir -p $d/tools
  if [ $r = now ]; then cp index.html $d/; else git fetch -q --depth 1 origin "$r" && git show FETCH_HEAD:index.html > $d/index.html; fi
  cp /tmp/make_test.py $d/tools/; python3 $d/tools/make_test.py
  node tests/perf/bench.mjs $d/test.html "perf-out/$E.${S//,/_}.${r//\//_}.json" $E "$S" || true
done
