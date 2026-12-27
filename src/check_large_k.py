# python3 -I src/check_large_k.py : exact check of step 3 of LARGE_K.md + small sanity tests. Deterministic, < 1 s.
from math import comb
from fractions import Fraction as F
from itertools import combinations
LN2=F(693148,10**6)                     # > ln 2 = 0.693147180...
def ln_up(x): return LN2*(x**16).bit_length()/16   # x^16 < 2^bitlength
def beats(k,q):
    n=(q-1)**2+1
    return F(comb(n,k),comb(q,k))*(1+ln_up(comb(n-k,q-k)))+1 < comb((k-1)**2+1,k)
ok=[];wit={}
for k in range(3,300):
    w=next((q for q in sorted(range(k,k+k//2+2),key=lambda q:abs(4*q-5*k)) if beats(k,q)),None) if k>=34 else next((q for q in range(k,2*k+3) if beats(k,q)),None)
    if w: ok.append(k);wit[k]=w
print("k with M(k,q)<C((k-1)^2+1,k), 3<=k<300:",ok[0],"..",ok[-1],"contiguous",ok==list(range(ok[0],300)))
print("witness q for k=34,50,100:",wit[34],wit[50],wit[100])
# step 4 at k=100 (floats, margin 100x)
from math import log,exp
k=100;r=25/16*4/5**1.25
print("r=%.5f  R(100)=%.4f"%(r,r**k*exp(.79)*6*(5*k/4+1)*(1+k/2*log(5*k/4))))
# theorem 2/3: monotone k-sets of the block orders are exactly the k-sets inside a block
def mono(sizes,k):
    b=[i for i,s in enumerate(sizes) for _ in range(s)];n=len(b)
    pos2=sorted(range(n),key=lambda v:(-b[v],v));p=[0]*n
    for i,v in enumerate(pos2):p[v]=i
    return [e for e in combinations(range(n),k) if len({p[x]<p[y] for x,y in combinations(e,2)})==1],b
for k,sz in [(3,(3,2)),(3,(3,3)),(3,(5,2)),(4,(4,3,3)),(4,(4,4,3)),(4,(5,3,4))]:
    m,b=mono(sz,k); assert all(len({b[x] for x in e})==1 for e in m) and len(m)==sum(comb(s,k) for s in sz)
    print("blocks",sz,"k",k,"monotone",len(m))
