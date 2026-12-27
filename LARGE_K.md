# Question 5.4 for large k: the answer is no for every k ≥ 34

Notation: f_sES(k) is the minimum number of edges of a k-graph with the strong Erdős–Szekeres
property (for every pair of linear orders <₁, <₂ of the vertices, some edge gets from <₂ the same
order as from <₁, or the reverse). An edge, or any vertex set, with this last property is called
*monotone* for (<₁, <₂). Put N = (k−1)²+1 and, for q ≥ k, n = (q−1)²+1. Question 5.4 of Jiang,
Lamaison and Ouyang (arXiv:2509.08692, Definition 1.7) asks whether f_sES(k) = C(N, k).

## Theorem 1. f_sES(k) < C(N, k) for every k ≥ 34

Moreover f_sES(k) ≤ C(N, k) · 0.836^k · O(k² log k).

**Step 1 (reduction).** Let q ≥ k and let H be a k-graph on n vertices such that every set of q
vertices contains an edge. Then H has the strong property: given <₁, <₂, the Erdős–Szekeres theorem
gives a monotone set Q of q vertices among the n = (q−1)²+1, and an edge inside Q is monotone too.
(q = k gives back the bound C(N, k).)

**Step 2 (few edges suffice).** Let p = C(q,k)/C(n,k), U = C(n,q) and D = Up = C(n−k, q−k) ≥ 1. Pick
t = ⌈ln(D)/p⌉ k-sets independently and uniformly at random. The expected number of q-sets containing
none of them is U(1−p)^t ≤ U e^(−pt) ≤ U/D = 1/p. Add one edge inside each such q-set. So some H as in
Step 1 has at most t + 1/p edges, and

    f_sES(k) ≤ M(k,q) := [C(n,k)/C(q,k)] · (1 + ln C(n−k, q−k)) + 1.

**Step 3 (34 ≤ k ≤ 299).** `src/check_large_k.py` verifies M(k,q) < C(N,k) for an explicit q for
each of these k, in exact rational arithmetic with a rational upper bound for the logarithm. For
example q = 40 for k = 34.

**Step 4 (k ≥ 100).** Take q = ⌊5k/4⌋.

(a) C(n,k)/C(N,k) = ∏_{i<k} (n−i)/(N−i). Each factor increases with i because n ≥ N, so the product is
at most ((n−k+1)/(N−k+1))^k. Here n−k+1 = (q−1)²+2−k ≤ (25/16)k² − (7/2)k + 3 = (25/16)(k² − 2.24k + 1.92)
and N−k+1 = k²−3k+3. The quotient is at most (25/16)(1 + 0.76k/(k²−3k+3)), so the product is at most
(25/16)^k · exp(0.76k²/(k²−3k+3)) ≤ (25/16)^k · e^0.79.

(b) In the binomial expansion of (k/q + (q−k)/q)^q = 1 the largest of the q+1 terms is the one of index
k, so C(q,k) ≥ e^G(q)/(q+1) with G(x) = x ln x − k ln k − (x−k) ln(x−k). We have
G(5k/4) = k ln(5^(5/4)/4). Also G is increasing, q > 5k/4 − 1, and G′(x) = ln(x/(x−k)) ≤ ln((5k−4)/(k−4)) < ln 6
on [5k/4−1, 5k/4]. Hence C(q,k) ≥ (5^(5/4)/4)^k / (6(q+1)).

(c) ln C(n−k, q−k) ≤ (q−k) ln n ≤ (k/2) ln(5k/4), because n ≤ q².

Together, M(k,q)/C(N,k) ≤ r^k · e^0.79 · 6(5k/4+1)(1 + (k/2) ln(5k/4)) + 1/C(N,k), where
r = (25/16)·4/5^(5/4) < 0.836. For k = 100 the first term is less than 0.007, and its logarithmic
derivative is at most ln r + 2.3/k < 0 for k ≥ 100. So the ratio is less than 1. ∎

## Theorem 2. f_sES(k) > (k−1)^(k−1) for every k ≥ 3

Let H have the strong property and let V = P₁ ∪ … ∪ P_{k−1} be any partition of its vertices. Let <₁ put
the blocks in the order P₁, …, P_{k−1}, and let <₂ keep the same order inside each block but reverse the
order of the blocks. Two vertices in the same block are ordered the same way by <₁ and <₂, two vertices in
different blocks are ordered oppositely. A k-set on which <₂ agrees with <₁ lies in one block; a k-set
on which it is reversed would meet k blocks, which is impossible. So every colouring of V with k−1
colours has a monochromatic edge. A uniformly random colouring has |E|/(k−1)^(k−1) of them on
average, so |E| ≥ (k−1)^(k−1). Equality is excluded because the constant colouring has |E| > 1. ∎

## Theorem 3. A k-graph with fewer than C(N, k) edges and the strong property has at least (k−1)²+3 vertices (k ≥ 3)

Fewer than N vertices are never enough (Jiang–Lamaison–Ouyang). Use the orders from the proof of
Theorem 2.

- *N vertices.* For any k-set A take A and k−2 blocks of size k−1. Then A is the only monotone k-set,
  so A is an edge, and all C(N,k) sets are edges. (Already noted by Jiang, Lamaison and Ouyang.)
- *N+1 = (k−1)²+2 vertices.* For disjoint k-sets A, B take A, B and k−3 blocks of size k−1. Then A and B
  are the only monotone k-sets, so one of them is an edge. Hence the non-edges form an intersecting
  family. As N+1 ≥ 2k (that is, (k−1)(k−3) ≥ 0), the Erdős–Ko–Rado theorem gives at most C(N, k−1)
  non-edges, so |E| ≥ C(N+1,k) − C(N,k−1) = C(N,k). ∎

## What is not proved

- Nothing is claimed for 4 ≤ k ≤ 33. For these k the bound M(k,q) is not below C(N,k) for any q
  (computed for q ≤ 2k; for q ≥ 2k−3 it increases with q; see `src/check_large_k_independent.py`), which does not mean that the answer is yes. The number 34 is
  the threshold of this method, not necessarily the true one.
- The hypergraphs of Theorem 1 are shown to exist, not constructed.
- An exponential gap remains between (k−1)^(k−1) and about (2.273k)^k.

## Check it

    python3 -I src/check_large_k.py
    python3 -I src/check_large_k_independent.py

Both need only the standard library, use no randomness and take a few seconds. The first covers
Step 3 and small cases of the block orders. The second, written separately, repeats Step 3 and
covers k ≤ 33. They also print two illustrative floating-point computations that the proof does not
use. Expected output: [`expected_output_large_k.txt`](expected_output_large_k.txt).
Step 4 and Theorems 2 and 3 are proofs by hand. The whole text was reviewed by a second AI agent
that had not taken part in writing it; it was not peer reviewed.
