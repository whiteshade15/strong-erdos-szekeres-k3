#!/bin/sh
# How data/g5.txt .. data/g9.txt were produced (nauty 2.9.3: genbg, listg). Not needed to check
# the proof: run_checks.sh re-checks completeness of these lists without nauty.
# Class 1 = the n vertices, class 2 = the 9 edges; -c connected, -z distinct edges,
# -d3:3 vertex degree >= 3 and edge size >= 3, -D9:3 edge size <= 3.
for n in 5 6 7 8 9; do
  genbg -c -z -q -d3:3 -D9:3 $n 9 27:27 | listg -e | python3 src/listg_to_triples.py $n > data/g$n.txt
done
