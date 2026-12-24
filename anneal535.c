// Simulated annealing search for an admissible set of size K in [1,N]
// (no three distinct elements with equal pairwise gcds), Erdős #535 r=3.
// Heuristic only: any set found is checked directly by verify535.py.
// Usage: anneal535 N K iters seed
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int gcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
 int N=atoi(argv[1]),K=atoi(argv[2]); long iters=atol(argv[3]); srand(atoi(argv[4]));
 int cap=800000,nt=0; int (*tr)[3]=malloc(cap*sizeof(*tr));
 for(int a=1;a<=N;a++)for(int b=a+1;b<=N;b++)for(int c=b+1;c<=N;c++){
   int g=gcd(a,b); if(g==gcd(b,c)&&g==gcd(a,c)){tr[nt][0]=a;tr[nt][1]=b;tr[nt][2]=c;nt++;}}
 fprintf(stderr,"triples=%d\n",nt);
 int *deg=calloc(N+1,sizeof(int));
 for(int i=0;i<nt;i++)for(int j=0;j<3;j++)deg[tr[i][j]]++;
 int **adj=malloc((N+1)*sizeof(int*)); int *fill=calloc(N+1,sizeof(int));
 for(int x=1;x<=N;x++)adj[x]=malloc(deg[x]*sizeof(int));
 for(int i=0;i<nt;i++)for(int j=0;j<3;j++){int x=tr[i][j];adj[x][fill[x]++]=i;}
 // pair thirds: for pair (a,b), list of c with {a,b,c} forbidden
 int **pairthird=calloc((N+1)*(N+1),sizeof(int*));
 int *pairdeg=calloc((N+1)*(N+1),sizeof(int));
 for(int i=0;i<nt;i++){int a=tr[i][0],b=tr[i][1],c=tr[i][2];
   pairdeg[a*(N+1)+b]++;pairdeg[a*(N+1)+c]++;pairdeg[b*(N+1)+c]++;}
 for(int a=1;a<=N;a++)for(int b=a+1;b<=N;b++)
   if(pairdeg[a*(N+1)+b])pairthird[a*(N+1)+b]=malloc(pairdeg[a*(N+1)+b]*sizeof(int));
 int *pfill=calloc((N+1)*(N+1),sizeof(int));
 for(int i=0;i<nt;i++){int a=tr[i][0],b=tr[i][1],c=tr[i][2];
   pairthird[a*(N+1)+b][pfill[a*(N+1)+b]++]=c;
   pairthird[a*(N+1)+c][pfill[a*(N+1)+c]++]=b;
   pairthird[b*(N+1)+c][pfill[b*(N+1)+c]++]=a;}
 int *inset=calloc(N+1,sizeof(int)); int *set=malloc(K*sizeof(int));
 int *perm=malloc(N*sizeof(int)); for(int i=0;i<N;i++)perm[i]=i+1;
 for(int i=N-1;i>0;i--){int j=rand()%(i+1);int t=perm[i];perm[i]=perm[j];perm[j]=t;}
 for(int i=0;i<K;i++){set[i]=perm[i];inset[perm[i]]=1;}
 long cost=0; int *bad=calloc(N+1,sizeof(int));
 for(int i=0;i<nt;i++){int a=tr[i][0],b=tr[i][1],c=tr[i][2];int s=inset[a]+inset[b]+inset[c];
   if(s==3){cost++;bad[a]++;bad[b]++;bad[c]++;}
   else if(s==2){if(!inset[a])bad[a]++;if(!inset[b])bad[b]++;if(!inset[c])bad[c]++;}}
 long best=cost; int *bestset=malloc(K*sizeof(int)); memcpy(bestset,set,K*sizeof(int));
 fprintf(stderr,"init cost=%ld\n",cost);
 double T0=1.5,T1=0.005;
 for(long it=0;it<iters && best>0;it++){
   double T=T0*pow(T1/T0,(double)it/iters);
   int ui=rand()%K,u=set[ui],v=1+rand()%N; if(inset[v])continue;
   int lo=u<v?u:v,hi=u<v?v:u,both=0;
   int *pt=pairthird[lo*(N+1)+hi];
   if(pt)for(int i=0;i<pairdeg[lo*(N+1)+hi];i++)if(inset[pt[i]])both++;
   long delta=-bad[u]+(bad[v]-both);
   if(delta<=0||(double)rand()/RAND_MAX<exp(-delta/T)){
     for(int i=0;i<deg[u];i++){int ti=adj[u][i];int a=tr[ti][0],b=tr[ti][1],c=tr[ti][2];
       int s=inset[a]+inset[b]+inset[c];
       if(s==3){bad[a]--;bad[b]--;bad[c]--;}
       else if(s==2){if(!inset[a])bad[a]--;if(!inset[b])bad[b]--;if(!inset[c])bad[c]--;}}
     inset[u]=0; inset[v]=1; set[ui]=v; cost+=delta; bad[v]=0;
     for(int i=0;i<deg[v];i++){int ti=adj[v][i];int a=tr[ti][0],b=tr[ti][1],c=tr[ti][2];
       int s=inset[a]+inset[b]+inset[c];
       if(s==3){bad[a]++;bad[b]++;bad[c]++;}
       else if(s==2){if(!inset[a])bad[a]++;if(!inset[b])bad[b]++;if(!inset[c])bad[c]++;}}
     bad[u]=0;
     for(int i=0;i<deg[u];i++){int ti=adj[u][i];int a=tr[ti][0],b=tr[ti][1],c=tr[ti][2];
       if(inset[a]+inset[b]+inset[c]==2)bad[u]++;}
     if(cost<best){best=cost;memcpy(bestset,set,K*sizeof(int));
       fprintf(stderr,"it=%ld cost=%ld T=%.3f\n",it,best,T);}
   }
 }
 for(int i=0;i<K;i++)for(int j=i+1;j<K;j++)if(bestset[j]<bestset[i]){int t=bestset[i];bestset[i]=bestset[j];bestset[j]=t;}
 printf("N=%d K=%d bestcost=%ld set:",N,K,best);
 for(int i=0;i<K;i++)printf(" %d",bestset[i]);
 printf("\n");
 return 0;
}
