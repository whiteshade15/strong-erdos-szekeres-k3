// Independent of nauty. For a list of 3-graphs (n m triples): checks each has 9 distinct
// edges, is connected, min degree >= 3; computes a canonical form by brute force over all
// n! relabelings to check the list has no two isomorphic graphs; sums n!/|Aut|.
#include <bits/stdc++.h>
using namespace std;
int main(){ int n,m; long long tot=0,g=0; set<vector<int>> canon; bool okall=true;
  while(cin>>n>>m){ vector<array<int,3>> E(m); set<array<int,3>> S; vector<int> deg(n,0);
    for(auto&e:E){cin>>e[0]>>e[1]>>e[2]; sort(e.begin(),e.end()); S.insert(e); for(int t:e)deg[t]++;}
    int p0[16]; iota(p0,p0+n,0); function<int(int)> f=[&](int x){return p0[x]==x?x:p0[x]=f(p0[x]);};
    for(auto&e:E){p0[f(e[0])]=f(e[1]); p0[f(e[1])]=f(e[2]);}
    bool conn=true; for(int v=1;v<n;v++) if(f(v)!=f(0)) conn=false;
    if(m!=9||(int)S.size()!=9||!conn||*min_element(deg.begin(),deg.end())<3){okall=false; printf("BAD INPUT\n");}
    vector<int> p(n); iota(p.begin(),p.end(),0); long long aut=0,fac=0; vector<int> best;
    do{ fac++; vector<int> code; for(auto&e:E){array<int,3> q={p[e[0]],p[e[1]],p[e[2]]}; sort(q.begin(),q.end()); code.push_back(q[0]*256+q[1]*16+q[2]);}
      sort(code.begin(),code.end()); vector<int> orig; 
      if(best.empty()||code<best) best=code;
      bool isaut=true; for(auto&e:E){array<int,3> q={p[e[0]],p[e[1]],p[e[2]]}; sort(q.begin(),q.end()); if(!S.count(q)){isaut=false;break;}} if(isaut)aut++;
    }while(next_permutation(p.begin(),p.end()));
    if(!canon.insert(best).second){okall=false; printf("DUPLICATE CLASS\n");}
    tot+=fac/aut; g++; }
  printf("classes=%lld distinct=%zu labelled=%lld inputs_ok=%s\n",g,canon.size(),tot,okall?"yes":"no");}
