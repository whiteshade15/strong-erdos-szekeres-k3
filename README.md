# Strong Erdős–Szekeres property: f_sES(3) = 10, and fewer edges for k ≥ 34

A 3-graph H = (V, E) (a set E of 3-element subsets of a finite set V) has the **strong
Erdős–Szekeres property** if for **every** pair of linear orders <₁, <₂ of V there is an edge on
which <₂ induces either the same order as <₁ or its reverse. Let f_sES(3) be the minimum number of
edges of a 3-graph with this property. The Erdős–Szekeres theorem (every sequence of 5 distinct
numbers has a monotone subsequence of length 3) shows that the complete 3-graph K₅⁽³⁾ has it, so
f_sES(3) ≤ C(5,3) = 10. For k-graphs, f_sES(k) is defined in the same way, with edges of size k.

Jiang, Lamaison and Ouyang (Question 5.4 of the paper below) ask whether
f_sES(k) = C((k−1)²+1, k) for every k, that is, whether more vertices can ever save edges.

## Results

- **k = 3: yes.** f_sES(3) = 10. Computer-assisted proof, below.
- **Every k ≥ 34: no.** f_sES(k) < C((k−1)²+1, k): with more vertices, fewer edges are enough. The proof
  is short (a probabilistic argument, plus an exact computer check for 34 ≤ k ≤ 299) and is in
  [LARGE_K.md](LARGE_K.md), with two related bounds.
- **4 ≤ k ≤ 33: open**, as far as we know.

## The case k = 3

**Theorem.** f_sES(3) = 10. So the answer to Question 5.4 is yes for k = 3.

The proof below reduces the claim to 7847 small 3-graphs and checks each one by computer, with a
certificate that a second program re-checks.

## Proof

**Point picture.** Given orders <₁, <₂ of V, map each vertex v to the point (rank of v in <₁,
rank of v in <₂). The n points have distinct x and distinct y coordinates, and an edge is
*monotone* (same order or reverse) exactly when its three points form an increasing or a
decreasing chain. A pair (<₁, <₂) with no monotone edge is called a *bad configuration* of H; H has
the property if and only if it has no bad configuration. Adding edges preserves the property and
removing vertices that lie in no edge does not change it.

Suppose some 3-graph with at most 9 edges has the property. Take one, H, with the least number m of
edges, and with no vertex outside all edges.

**Lemma 1 (H is connected).** Otherwise V = V₁ ⊔ V₂ with every edge inside V₁ or inside V₂, and
each part has fewer than m edges, so each has a bad configuration. Put V₁ before V₂ in both orders:
every edge keeps its non-monotone pattern, so H has a bad configuration.

**Lemma 2 (every vertex has degree ≥ 3).** Let v lie in d ∈ {1, 2} edges. H − v has m − d < m edges,
so it has a bad configuration; we add v as a new point (any x-gap and y-gap). Only the edges {v,a,b}
through v can become monotone.
- d = 1, edge {v,a,b}: if a, b form an increasing pair, put v to the right of and below every
  point; if decreasing, to the right of and above every point.
- d = 2, both pairs increasing: v right of and below everything; both decreasing: right and above.
- d = 2, an increasing pair (a,b) with x_a < x_b and a decreasing pair (c,d) with x_c < x_d (they
  may share a point). Putting v *below all points* with x_v in a gap just right of x_a works when
  x_a < x_d; *above all points* just left of x_b works when x_c < x_b; *left of all points* just
  above y_a works when y_a < y_c; *right of all points* just above y_d works when y_d < y_b. (For
  example, below all: the triple with (a,b) is monotone only if x_v < x_a, the triple with (c,d)
  only if x_v > x_d.) The two placements above or below already suffice: if both fail, then x_c ≥ x_b > x_a ≥ x_d > x_c
  (equalities can occur when the pairs share a point), which is impossible.

So H has a bad configuration, a contradiction. `src/extension_lemma.py` re-checks this lemma
exhaustively: for every relative position of the ≤ 2d other points and every choice of d pairs
covering them, it tries every insertion gap. (For d = 3 the same script finds 2 positions where no
gap works, so the lemma stops at degree 2.)

**Lemma 3 (reduction).** By Lemma 2, 3n ≤ Σ deg = 3m, so n ≤ m ≤ 9. Also n ≥ 5: for n ≤ 4, H is contained in K₄⁽³⁾, which lacks
the property (control in `data/controls.txt`), and removing edges preserves lacking it. As
C(n,3) ≥ 10, add 9 − m edges on V. The result is a connected 3-graph with exactly 9 edges, minimum
degree ≥ 3 and 5 ≤ n ≤ 9 vertices, and it has the property.

**Computation.** `data/g5.txt` … `data/g9.txt` list these 3-graphs up to isomorphism: 1, 241, 3639,
3819 and 147 graphs (7847 in total; one per line: `n m` then the edges). For each of them
`src/find_bad.cpp` finds a bad configuration by depth-first search, and `src/verify_cert.py`, a
separate program, checks every one of these certificates. So none has the property, which
contradicts Lemma 3. ∎

**Completeness of the lists** is checked without the program that produced them (nauty `genbg`,
see `generate_lists.sh`). `src/classes.cpp` checks that every listed graph is connected, has 9
distinct edges and minimum degree ≥ 3, that no two are isomorphic (canonical form by brute force
over all n! relabellings), and computes Σ n!/|Aut(G)|, the number of labelled copies. `src/countlab.cpp`
counts the labelled 3-graphs on {0,…,n−1} with these properties directly. The two numbers agree:
10; 132 800; 16 059 610; 130 510 800; 28 785 540. Hence every such labelled graph is isomorphic to
exactly one listed graph.

## Check the case k = 3

    sh run_checks.sh

Needs `g++` and `python3` (standard library only). It runs in about 5 minutes, uses no randomness,
and should print [`expected_output.txt`](expected_output.txt).

The proof was also re-checked by a second, independently written set of programs (other algorithms
for the extension lemma, the bad configurations, the labelled counts and the isomorphism classes);
they give the same numbers.

## Novelty

We found no earlier answer to Question 5.4, for k = 3 or for large k. We looked at the arXiv
versions 1 to 3 of the paper below (version 3, of 1 October 2026, still asks the question; we could
not read the journal text itself), at the works citing it (OpenAlex and Semantic Scholar, December
2026: Barbosa arXiv:2612.16926 and Xu arXiv:2612.34718, both on Property O), at arXiv and general
web searches for the property's names, and at GitHub (code search for k = 3, repository search for
large k). This does not prove that nobody settled these cases before; the authors may consider them
easy.

## Source

- S. Jiang, A. Lamaison, M. Ouyang, *Property O and Erdős–Szekeres properties in linear
  hypergraphs*, Discrete Mathematics 350 (2027), Article 115431, https://doi.org/10.1016/j.disc.2026.115431,
  arXiv:2509.08692 (Definition 1.7 and Question 5.4).

## Author

Cyrus White (whiteshade15), December 2026. Found and checked with AI assistance (Claude).

MIT License.
