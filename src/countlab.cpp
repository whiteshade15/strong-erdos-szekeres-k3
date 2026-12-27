// Count labelled connected 3-graphs on [n] with exactly 9 edges and min degree >= 3,
// by plain subset DFS (independent of nauty). Usage: countlab n
#include <bits/stdc++.h>
using namespace std;
int n; vector<array<int,3>> T; int deg[16]; int ch[9]; long long cnt=0;
bool connected(){ int p[16]; iota(p,p+n,0); function<int(int)> f=[&](int x){return p[x]==x?x:p[x]=f(p[x]);};
  for(int i=0;i<9;i++){auto&e=T[ch[i]]; p[f(e[0])]=f(e[1]); p[f(e[1])]=f(e[2]);}
  for(int v=1;v<n;v++) if(f(v)!=f(0)) return false; return true;}
void dfs(int start,int k){
  int def=0; for(int v=0;v<n;v++) def+=max(0,3-deg[v]);
  if(def>3*(9-k)) return;
  if(k==9){ if(connected()) cnt++; return; }
  for(int i=start;i<(int)T.size();i++){
    if((int)T.size()-i < 9-k) return;
    ch[k]=i; for(int t=0;t<3;t++) deg[T[i][t]]++;
    dfs(i+1,k+1);
    for(int t=0;t<3;t++) deg[T[i][t]]--;
  }
}
int main(int c,char**v){ n=atoi(v[1]);
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int d=b+1;d<n;d++)T.push_back({a,b,d});
  dfs(0,0); printf("n=%d labelled=%lld\n",n,cnt);}
