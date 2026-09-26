/* Reviewer's own low-index enumerator (written from scratch; standardized coset tables with
   full relator scanning/deduction). Counts subgroups of index <= NMAX, then conjugacy classes by
   re-standardizing from every base point, and prints permutation images for index NMAX. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include WORDS
#define NCOL (2*NG)
static int NMAX; static long nodes, nsub[16];
typedef struct { int t[16][NCOL]; int n; } Tab;
static Tab found[64]; static int nfound;
static int deduce(Tab *T){
  int changed=1;
  while(changed){ changed=0;
    for(int r=0;r<NR;r++) for(int p=0;p<T->n;p++){
      const int *w=RW[r]; int L=RLEN[r]; int cur=p,i=0;
      while(i<L && T->t[cur][w[i]]>=0){cur=T->t[cur][w[i]];i++;}
      if(i==L){ if(cur!=p) return 0; continue; }
      int c2=p,j=L-1;
      while(j>i && T->t[c2][w[j]^1]>=0){c2=T->t[c2][w[j]^1];j--;}
      if(j==i){ int b=T->t[c2][w[i]^1]; if(b>=0 && b!=cur) return 0;
        if(b<0){ T->t[cur][w[i]]=c2; T->t[c2][w[i]^1]=cur; changed=1; } }
    } }
  return 1;
}
static void rec(Tab *T){
  nodes++;
  int a=-1,g=-1;
  for(int p=0;p<T->n && a<0;p++) for(int c=0;c<NCOL;c++) if(T->t[p][c]<0){a=p;g=c;break;}
  if(a<0){ nsub[T->n]++; if(T->n==NMAX && nfound<64) found[nfound++]=*T; return; }
  for(int b=0;b<=T->n && b<NMAX;b++){
    Tab U=*T;
    if(b==U.n){ for(int c=0;c<NCOL;c++) U.t[b][c]=-1; U.n++; }
    else if(U.t[b][g^1]>=0) continue;
    U.t[a][g]=b; U.t[b][g^1]=a;
    if(deduce(&U)) rec(&U);
  }
}
/* canonical relabel from base point b: BFS in column order; returns encoded table */
static void canon(const Tab *T,int b,int *out){
  int lab[16],ord[16],k=1; for(int i=0;i<T->n;i++) lab[i]=-1; lab[b]=0; ord[0]=b;
  for(int q=0;q<k;q++) for(int c=0;c<NCOL;c++){int y=T->t[ord[q]][c]; if(lab[y]<0){lab[y]=k;ord[k++]=y;}}
  for(int q=0;q<T->n;q++) for(int c=0;c<NCOL;c++) out[q*NCOL+c]=lab[T->t[ord[q]][c]];
}
int main(int argc,char**argv){
  NMAX=atoi(argv[1]); Tab T; memset(&T,0,sizeof T); T.n=1; for(int c=0;c<NCOL;c++) T.t[0][c]=-1;
  rec(&T);
  for(int n=1;n<=NMAX;n++){
    /* classes only computed for n==NMAX from stored tables; others: subgroup counts */
    printf("index %d: subgroups %ld\n",n,nsub[n]); }
  /* conjugacy classes at index NMAX */
  int ncls=0; static int key[64][16*NCOL]; int cls[64];
  for(int f=0;f<nfound;f++){ int best[16*NCOL],tmp[16*NCOL]; canon(&found[f],0,best);
    for(int b=1;b<NMAX;b++){ canon(&found[f],b,tmp); if(memcmp(tmp,best,sizeof(int)*NMAX*NCOL)<0) memcpy(best,tmp,sizeof(int)*NMAX*NCOL);}
    int hit=-1; for(int k=0;k<ncls;k++) if(!memcmp(key[k],best,sizeof(int)*NMAX*NCOL)) hit=k;
    if(hit<0){ memcpy(key[ncls],best,sizeof(int)*NMAX*NCOL); cls[ncls++]=f; } }
  printf("index %d classes %d (stored %d) nodes %ld\n",NMAX,ncls,nfound,nodes);
  for(int k=0;k<ncls;k++){ Tab *U=&found[cls[k]]; printf("class %d gens:",k);
    for(int g=0;g<NG;g++){ printf(" ["); for(int p=0;p<NMAX;p++) printf("%d%s",U->t[p][2*g],p<NMAX-1?",":""); printf("]"); } printf("\n"); }
  return 0;
}
