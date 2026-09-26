/* Reviewer's own exhaustive census (no GAP): transitive actions of
   G=<a,b | a b a = b a b, a^3 = b^3> on n points, n<=9, up to relabeling.
   a runs over one representative per cycle type, b over all n! permutations;
   classes counted by canonical BFS relabeling; image order by closure. */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#define MAXN 9
typedef unsigned char P[MAXN];
static int n;
static void mul(const unsigned char*x,const unsigned char*y,unsigned char*z){for(int i=0;i<n;i++)z[i]=y[x[i]];} /* z = x then y */
static int eq(const unsigned char*x,const unsigned char*y){return memcmp(x,y,n)==0;}
static int transitive(P a,P b){int seen[MAXN]={0},st[MAXN],sp=0,c=1;seen[0]=1;st[sp++]=0;
 while(sp){int p=st[--sp];int q[2]={a[p],b[p]};for(int j=0;j<2;j++)if(!seen[q[j]]){seen[q[j]]=1;c++;st[sp++]=q[j];}}
 /* forward images suffice for finite perms */ return c==n;}
static void canon(P a,P b,unsigned char*out){ /* min over start points of BFS relabel of (a,b) */
 unsigned char best[2*MAXN];int have=0;
 for(int s=0;s<n;s++){int lab[MAXN];for(int i=0;i<n;i++)lab[i]=-1;int ord[MAXN],h=0,tl=0;lab[s]=0;ord[tl++]=s;
  while(h<tl){int p=ord[h++];int q[2]={a[p],b[p]};for(int j=0;j<2;j++)if(lab[q[j]]<0){lab[q[j]]=tl;ord[tl++]=q[j];}}
  unsigned char cur[2*MAXN];for(int i=0;i<n;i++){cur[i]=lab[a[ord[i]]];cur[n+i]=lab[b[ord[i]]];}
  if(!have||memcmp(cur,best,2*n)<0){memcpy(best,cur,2*n);have=1;}}
 memcpy(out,best,2*n);}
static long grouporder(P a,P b){ /* closure, n<=9 so at most 362880 elements */
 static unsigned char *el=0; if(!el) el=malloc(362880*MAXN); long cnt=1; for(int i=0;i<n;i++)el[i]=i;
 /* naive: hash via perm rank */ static char *mark=0; if(!mark) mark=malloc(362880); memset(mark,0,362880);
 int fact[10]={1,1,2,6,24,120,720,5040,40320,362880};
 #define RANK(p) ({long r=0;int used[MAXN]={0};for(int ii=0;ii<n;ii++){int c2=0;for(int jj=0;jj<p[ii];jj++)if(!used[jj])c2++;r+=c2*(long)fact[n-1-ii];used[p[ii]]=1;}r;})
 mark[RANK(el)]=1; long h=0;
 while(h<cnt){unsigned char *g=el+h*MAXN;h++;const unsigned char*gs[2]={a,b};
  for(int j=0;j<2;j++){unsigned char z[MAXN];mul(g,gs[j],z);long r=RANK(z);if(!mark[r]){mark[r]=1;memcpy(el+cnt*MAXN,z,n);cnt++;}}}
 return cnt;}
/* storage of canonical forms */
static unsigned char forms[200000][2*MAXN]; static long ords[200000]; static int nf;
static int cmpf(const void*x,const void*y){return memcmp(x,y,2*n);}
int main(int argc,char**argv){
 for(n=1;n<=9;n++){
  /* partitions of n -> reps */
  int parts[40][MAXN],np=0,cur[MAXN];
  /* generate partitions */
  void gen(int rem,int maxp,int len){ if(rem==0){for(int i=0;i<len;i++)parts[np][i]=cur[i];parts[np][len]=0;np++;return;}
   for(int p=(rem<maxp?rem:maxp);p>=1;p--){cur[len]=p;gen(rem-p,p,len+1);} }
  gen(n,n,0); nf=0; long transhoms=0;
  int fact[10]={1,1,2,6,24,120,720,5040,40320,362880};
  for(int pi=0;pi<np;pi++){P a;int pos=0;long cent=1;int mult[MAXN+1]={0};
   for(int i=0;parts[pi][i];i++){int L=parts[pi][i];for(int j=0;j<L;j++)a[pos+j]=pos+(j+1)%L;pos+=L;cent*=L;mult[L]++;}
   for(int L=1;L<=n;L++)cent*=fact[mult[L]];
   long clsize=fact[n]/cent; long sols=0;
   P b;int c[MAXN];for(int i=0;i<n;i++){b[i]=i;c[i]=0;}
   int i=0; int first=1;
   while(1){
    if(first){first=0;} else { while(i<n && c[i]>=i){c[i]=0;i++;} if(i>=n)break;
      if(i%2==0){unsigned char t=b[0];b[0]=b[i];b[i]=t;}else{unsigned char t=b[c[i]];b[c[i]]=b[i];b[i]=t;} c[i]++; i=0; }
    P ab,aba,ba,bab,a2,a3,b2,b3;
    mul(a,b,ab);mul(ab,a,aba);mul(b,a,ba);mul(ba,b,bab); if(!eq(aba,bab))continue;
    mul(a,a,a2);mul(a2,a,a3);mul(b,b,b2);mul(b2,b,b3); if(!NOCUBE && !eq(a3,b3))continue;
    if(!transitive(a,b))continue;
    sols++; unsigned char f[2*MAXN]; canon(a,b,f);
    int found=0; for(int k=0;k<nf;k++) if(!memcmp(forms[k],f,2*n)){found=1;break;}
    if(!found){memcpy(forms[nf],f,2*n);ords[nf]=grouporder(a,b);nf++;}
   }
   transhoms+=clsize*sols;
  }
  printf("n=%d classes=%d transitive_homs=%ld subgroups_of_index_n=%ld image_orders:",n,nf,transhoms,transhoms/fact[n-1]);
  for(int k=0;k<nf;k++)printf(" %ld",ords[k]); printf("\n"); fflush(stdout);
 }
 return 0;}
