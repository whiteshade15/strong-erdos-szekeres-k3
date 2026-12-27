# read listg -e output of bipartite incidence graphs (n vertices then 9 edge-nodes) -> "n m triples"
import sys
n=int(sys.argv[1]); lines=sys.stdin.read().split('\n'); i=0
while i<len(lines):
    if lines[i].startswith('Graph'):
        N,M=map(int,lines[i+1].split()); nums=[]; i+=2
        while len(nums)<2*M: nums+=list(map(int,lines[i].split())); i+=1
        edges={}
        for a,b in zip(nums[0::2],nums[1::2]):
            a,b=min(a,b),max(a,b); edges.setdefault(b,[]).append(a)
        tr=[sorted(v) for k,v in sorted(edges.items())]
        assert all(len(t)==3 for t in tr) and all(max(t)<n for t in tr)
        print(n,len(tr),' '.join(' '.join(map(str,t)) for t in tr))
    else: i+=1
