#!/bin/sh
# One-command reproduction of every computation in the proof that f_sES(3) = 10.
# Needs g++ and python3 (standard library only). Deterministic, no random seed. About 5 minutes.
set -e
cd "$(dirname "$0")"
W=$(mktemp -d)
for p in find_bad classes countlab; do g++ -O2 -o "$W/$p" "src/$p.cpp"; done
echo "== Lemma 2: a vertex of degree 1 or 2 can always be inserted"
python3 -I src/extension_lemma.py 1
python3 -I src/extension_lemma.py 2
echo "== Controls: K5 (STRONG), K5 minus an edge (BAD), K6 (STRONG), K4 (BAD)"
"$W/find_bad" < data/controls.txt
for n in 5 6 7 8 9; do
  echo "== n=$n"
  "$W/find_bad" < "data/g$n.txt" > "$W/cert$n.txt"
  python3 -I src/verify_cert.py "data/g$n.txt" "$W/cert$n.txt"
  "$W/classes" < "data/g$n.txt"
  "$W/countlab" "$n"
done
