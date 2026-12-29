#!/bin/bash
# Checks l1.py and l2.py against the FideLite JavaScript references and oracle.rs.
# Needs python3 (3.12+), node and rustc. Usage: test/run.sh [games]   (default 10; about 20 s a game)
set -u
cd "$(dirname "$0")"; N=${1:-10}; B=$(mktemp -d); trap 'rm -rf "$B"' EXIT; fail=0
rustc -O -o "$B/oracle" oracle.rs 2>/dev/null || { echo "oracle.rs does not build"; exit 1; }
ref() { [ "$1" = 1 ] && echo ref/L1_nonbrowser.cjs || echo ref/L2_noblocked.cjs; }
same() { node "$(ref "$1")" < "$B/m" > "$B/w"; python3 "../l$1.py" < "$B/m" 2>/dev/null | cmp -s - "$B/w"; }
for v in 1 2; do
  ok=0; n=0
  while read -r name moves; do case $name in ''|'#'*) continue;; esac
    printf '%b' "${moves// /\\n}\n" > "$B/m"; n=$((n+1)); if same $v; then ok=$((ok+1)); else echo "  FAIL l$v.py $name"; fail=1; fi
  done < sequences.txt; echo "l$v.py targeted games: $ok/$n"
done
while read -r v mode; do ok=0
  for s in $(seq 1 "$N"); do "$B/oracle" random "$s" "$mode" > "$B/m"; if same "$v"; then ok=$((ok+1)); else echo "  FAIL l$v.py seed $s mode $mode"; fail=1; fi; done
  echo "l$v.py random games, mode $mode: $ok/$N"
done <<< $'2 0\n2 1\n1 2'
"$B/oracle" probe < edge.txt > "$B/want"
for v in 1 2; do
  python3 probe.py ../l$v.py probe < edge.txt | cmp -s - "$B/want" && echo "l$v.py edge positions: ok" || { echo "  FAIL l$v.py edge positions"; fail=1; }
  while read -r want d fen; do got=$(FAST=1 python3 probe.py ../l$v.py perft "$fen" "$d"); [ "$got" = "$want" ] || { echo "  FAIL l$v.py perft $want got $got"; fail=1; }; done <<'P'
8902 3 rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq -
97862 3 r3k2r/p1ppqpb1/bn2pnp1/3PN3/1p2P3/2N2Q1p/PPPBBPPP/R3K2R w KQkq -
43238 4 8/2p5/3p4/KP5r/1R3p1k/8/4P1P1/8 w - -
9467 3 r3k2r/Pppp1ppp/1b3nbN/nP6/BBP1P3/q4N2/Pp1P2PP/R2Q1RK1 w kq -
62379 3 rnbq1k1r/pp1Pbppp/2p5/8/2B5/8/PPP1NnPP/RNBQK2R w KQ -
89890 3 r4rk1/1pp1qppp/p1np1n2/2b1p1B1/2B1P1b1/P1NP1N2/1PP1QPPP/R4RK1 w - -
P
  echo "l$v.py perft: done"
done
[ $fail = 0 ] && echo "all passed" || { echo "SOME CHECKS FAILED"; exit 1; }
