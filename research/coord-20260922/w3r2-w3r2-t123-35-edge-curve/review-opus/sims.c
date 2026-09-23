/* Independent low-index enumerator (coset tables + deduction), prints complete tables. */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#define MAXN 10
int N, T[MAXN][6], nR, RL[6], RW[6][32];
int tr[4096][2]; int ntr;
static int code(char ch){switch(ch){case 'a':return 0;case 'A':return 1;case 'b':return 2;case 'B':return 3;case 'c':return 4;default:return 5;}}
static void addrel(const char*s){int L=strlen(s);RL[nR]=L;for(int i=0;i<L;i++)RW[nR][i]=code(s[i]);nR++;}
static int check(int cnt){int ch=1;while(ch){ch=0;for(int r=0;r<nR;r++){int L=RL[r];int*w=RW[r];for(int i=0;i<cnt;i++){int f=i,p=0;while(p<L&&T[f][w[p]]>=0){f=T[f][w[p]];p++;}
 if(p==L){if(f!=i)return 0;continue;} int g=i,q=L;while(q>p&&T[g][w[q-1]^1]>=0){g=T[g][w[q-1]^1];q--;}
 if(q==p+1){int col=w[p];if(T[g][col^1]>=0)return 0; if(T[f][col]>=0) return 0; T[f][col]=g;tr[ntr][0]=f;tr[ntr][1]=col;ntr++; T[g][col^1]=f;tr[ntr][0]=g;tr[ntr][1]=col^1;ntr++;ch=1;}}}}return 1;}
long nsub=0;
static void rec(int cnt){for(int i=0;i<cnt;i++)for(int col=0;col<6;col++)if(T[i][col]<0){
  int top=(cnt<N)?cnt:cnt-1;
  for(int j=0;j<=top;j++){ if(j<cnt && T[j][col^1]>=0) continue;
    int base=ntr; T[i][col]=j;tr[ntr][0]=i;tr[ntr][1]=col;ntr++; T[j][col^1]=i;tr[ntr][0]=j;tr[ntr][1]=col^1;ntr++;
    int nc=(j==cnt)?cnt+1:cnt; if(check(nc)) rec(nc);
    while(ntr>base){ntr--;T[tr[ntr][0]][tr[ntr][1]]=-1;} }
  return;}
 nsub++; printf("%d",cnt); for(int i=0;i<cnt;i++)for(int col=0;col<6;col++)printf(" %d",T[i][col]); printf("\n");}
int main(int argc,char**argv){N=atoi(argv[1]);
 addrel("cbcbcBCBCB"); addrel("CBAbcbCBabcB"); addrel("CBabcBabCBAb");
 memset(T,-1,sizeof T); ntr=0; rec(1); fprintf(stderr,"total subgroups %ld\n",nsub); return 0;}
