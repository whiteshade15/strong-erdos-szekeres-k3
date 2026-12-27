# Independent check of certificates: for graph line i and "BAD x:... | y:..." line i,
# verify x and y are permutations of V and that no edge is monotone (same or reversed order).
import sys
G=open(sys.argv[1]).read().split('\n'); C=open(sys.argv[2]).read().split('\n')
G=[g for g in G if g.strip()]; C=[c for c in C if c.strip()]
assert len(G)==len(C), ('line count mismatch', len(G), len(C))
ok=0
for g,c in zip(G,C):
    if not g.strip(): continue
    a=list(map(int,g.split())); n,m=a[0],a[1]; E=[a[2+3*i:5+3*i] for i in range(m)]
    assert c.startswith('BAD'), c
    xs,ys=c[6:].split('| y:'); x=list(map(int,xs.split())); y=list(map(int,ys.split()))
    assert sorted(x)==list(range(n)) and sorted(y)==list(range(n))
    px={v:i for i,v in enumerate(x)}; py={v:i for i,v in enumerate(y)}
    for e in E:
        s1=sorted(e,key=lambda v:px[v]); s2=sorted(e,key=lambda v:py[v])
        assert s1!=s2 and s1!=s2[::-1], (g,c,e)
    ok+=1
print("certificates verified:",ok)
