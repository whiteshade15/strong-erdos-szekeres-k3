# Independent exact check of the bound M(k,q) of LARGE_K.md against C((k-1)^2+1,k); shares no code with check_large_k.py. Deterministic.
from math import comb
from fractions import Fraction as F
S=10**40
def atanh_enc(num,den):           # enclosure of 2*atanh(num/den)*S, 0<=num/den<=1/3
    lo=hi=0; t=S*num//den; tu=t+1; j=1
    while t>0:
        lo+=t//j; hi+=tu//j+1
        t=t*num*num//(den*den); tu=tu*num*num//(den*den)+1; j+=2
    return 2*lo, 2*(hi+2*tu+2)      # tail < 2*tu (ratio<=1/9)
L2=atanh_enc(1,3)
def ln_enc(x):
    b=x.bit_length()-1; m=F(x,2**b)      # 1<=m<2
    z=(m-1)/(m+1)
    z_n=z.numerator*10**45//z.denominator
    lo=atanh_enc(z_n,10**45)[0]; hi=atanh_enc(z_n+1,10**45)[1]
    return F(b*L2[0]+lo,S),F(b*L2[1]+hi,S)
import math
for x in (2,3,1000,10**30+7): 
    a,b=ln_enc(x); assert a<b and b-a<F(1,10**30) and abs(float(a)-math.log(x))<1e-12
def M(k,q):
    n=(q-1)**2+1; r=F(comb(n,k),comb(q,k)); a,b=ln_enc(comb(n-k,q-k))
    return r*(1+a)+1, r*(1+b)+1
C=lambda k:comb((k-1)**2+1,k)
def best(k):
    # for q>=2k-3 every factor ((q-1)^2+1-i)/(q-i), i<k, and D increase with q, so q<=2k is exhaustive
    return min(((M(k,q),q) for q in range(k,2*k+1)),key=lambda z:z[0][0])
for k in range(2,34):
    (lo,hi),q=best(k); assert lo>C(k),k          # rigorous LOWER bound on M exceeds C(N,k)
    assert all(M(k,q)[0]>C(k) for q in range(2*k,4*k+5))
    if k>=31 or k<5: print("k",k,"fails for every q; min M/C =",float(lo/C(k)),"q",q)
for k in range(34,300):
    q=min(range(k,2*k),key=lambda q:abs(5*k-4*q))
    cand=range(q-2,q+3)
    h,q=min((M(k,q)[1],q) for q in cand); assert h<C(k),k
    if k in(34,35,50,100,299): print("k",k,"beats, q",q,"M/C",float(h/C(k)))
print("34..299 all beat; 2..33 all fail for every q>=k")
# finer: same argument without e^{-pt} loss, optimal integer t, at k=33,32
from decimal import Decimal as D,getcontext
getcontext().prec=80
for k in (33,32):
    b=None
    for q in range(k+1,2*k):
        n=(q-1)**2+1;p=D(comb(q,k))/D(comb(n,k));U=D(comb(n,q));Dd=D(comb(n-k,q-k))
        l=-(1-p).ln() if p<1 else None
        if l is None: continue
        t=((U*l).ln()/l).to_integral_value(); 
        if t<0:t=D(0)
        v=(t+U*(-(l*t)).exp())/D(C(k)); b=min(b,(v,q)) if b else (v,q)
    print("k",k,"optimised t, q>k: ratio",float(b[0]),"q",b[1])
