# For every configuration of t points (a permutation pi of [t]: point i = (i, pi[i]))
# and every set of d pairs, test whether a new point v can be inserted (x-gap, y-gap)
# so that no triple {v,a,b} with {a,b} in the set is monotone.
import itertools, sys
d = int(sys.argv[1])
def mono(p,q,r):
    s = sorted([p,q,r])
    ys = [s[0][1], s[1][1], s[2][1]]
    return ys[0]<ys[1]<ys[2] or ys[0]>ys[1]>ys[2]
bad = 0; total = 0
for t in range(2, 2*d+1):
    for pi in itertools.permutations(range(t)):
        pts = [(2*i+1, 2*pi[i]+1) for i in range(t)]
        pairs = list(itertools.combinations(range(t), 2))
        for S in itertools.combinations(pairs, d):
            if len({x for p in S for x in p}) != t: continue  # pairs cover all t points
            total += 1
            ok = False
            for gx in range(t+1):
                for gy in range(t+1):
                    v = (2*gx, 2*gy)
                    if not any(mono(v, pts[a], pts[b]) for a,b in S):
                        ok = True; break
                if ok: break
            if not ok:
                bad += 1
                if bad <= 5: print("NOT extendable:", pi, S)
print("d=%d configurations=%d not_extendable=%d" % (d, total, bad))
