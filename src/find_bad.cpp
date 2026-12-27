// Strong Erdos-Szekeres property, k=3. For each 3-graph read from stdin
// (line: n m a1 b1 c1 ... ), search two orders <1,<2 of V such that no edge is
// monotone (<2 equal to or reverse of <1 on that edge). Prints a certificate
// "BAD x: v.. | y: v.." (vertices listed in <1 order and in <2 order) or "STRONG".
#include <bits/stdc++.h>
using namespace std;
int n,m; vector<array<int,3>> E; vector<vector<int>> inc;
int xidx[16], yr[16]; bool placed[16]; int seq[16];
bool dfs(int k){
  if(k==n) return true;
  for(int v=0;v<n;v++) if(!placed[v]){
    for(int s=0;s<=k;s++){
      // insert v with y-rank s among k placed vertices
      for(int i=0;i<k;i++){int u=seq[i]; if(yr[u]>=s) yr[u]++;}
      yr[v]=s; xidx[v]=k; placed[v]=true; seq[k]=v;
      bool ok=true;
      for(int ei:inc[v]){
        int a=-1,b=-1; bool all=true;
        for(int t=0;t<3;t++){int u=E[ei][t]; if(u==v) continue; if(!placed[u]){all=false;break;} if(a<0)a=u; else b=u;}
        if(!all) continue;
        if(xidx[a]>xidx[b]) swap(a,b);
        if((yr[a]<yr[b]&&yr[b]<yr[v])||(yr[a]>yr[b]&&yr[b]>yr[v])){ok=false;break;}
      }
      if(ok && dfs(k+1)) return true;
      placed[v]=false;
      for(int i=0;i<k;i++){int u=seq[i]; if(yr[u]>s) yr[u]--;}
    }
  }
  return false;
}
int main(){
  long long cnt=0,strong=0;
  while(cin>>n>>m){
    E.assign(m,{}); inc.assign(n,{});
    for(int i=0;i<m;i++){for(int t=0;t<3;t++)cin>>E[i][t]; for(int t=0;t<3;t++)inc[E[i][t]].push_back(i);}
    memset(placed,0,sizeof placed);
    cnt++;
    if(dfs(0)){
      vector<int> ys(n); for(int v=0;v<n;v++) ys[yr[v]]=v;
      printf("BAD x:"); for(int i=0;i<n;i++) printf(" %d",seq[i]);
      printf(" | y:"); for(int i=0;i<n;i++) printf(" %d",ys[i]); printf("\n");
    } else { strong++; printf("STRONG\n"); }
  }
  fprintf(stderr,"graphs=%lld strong=%lld\n",cnt,strong);
}
