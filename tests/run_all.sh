#!/bin/bash
# Rule tests. Run from anywhere. Needs only node. Takes about 10 minutes.
cd "$(dirname "$0")/.."; bad=0
for t in t47 t48 t49 t51 t57 t60 t70 t73 t76 t77 t78 t79 t80 t81 t82 t83 t84 t91 t93 t94 t95 t96 t97 t98 t99 t100 t101 t102 t103 t104 t105 t106 t107 t108 t109 t110 t111 t112 t113 t114 t115 t116 t117 t120 t123 t124 t125 t126 t127 t132 t135 t136 t137 t138 t142 bosses_test dog_test chest_test shelf_test grasp_test duel; do
  o=$(timeout 600 node tests/$t.js 2>&1); c=$?
  if [ $c -ne 0 ] || echo "$o" | grep -qE "FAIL|[1-9][0-9]* failed"; then bad=1; echo "FAIL $t"; echo "$o" | grep -A3 FAIL | head -12; else echo "ok   $t"; fi
done
[ $bad = 0 ] && echo "ALL PASS"; exit $bad
