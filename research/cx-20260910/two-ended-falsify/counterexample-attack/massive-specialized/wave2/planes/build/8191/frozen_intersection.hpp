// Solve the common-root problem for two early-tail pencils. All arithmetic exact.
#define main frozen_interval_main
#include "frozen_base.hpp"
#undef main
using Poly=std::array<I,5>;
I determinant(std::vector<std::vector<I>> q){
 int n=q.size();I det=1;
 for(int col=0;col<n;col++){
  int k=col;while(k<n&&!q[k][col])k++;if(k==n)return 0;
  if(k!=col){std::swap(q[k],q[col]);det=mod(-det);}I pivot=q[col][col];det=det*pivot%prime;I inv=powm(pivot,prime-2);
  for(int i=col+1;i<n;i++){I factor=q[i][col]*inv%prime;for(int j=col;j<n;j++)q[i][j]=mod(q[i][j]-factor*q[col][j]);}
 }return det;
}
Poly pencil(const std::vector<std::vector<I>>& m0,const std::vector<std::vector<I>>& m1,const std::array<int,8>& rows){
 std::array<std::array<I,12>,8> r{};
 for(int i=0;i<8;i++){
  for(int j=0;j<4;j++)r[i][j]=m0[rows[i]][j+3];
  int cols[4]={0,1,2,7};for(int j=0;j<4;j++){r[i][4+j]=m0[rows[i]][cols[j]];r[i][8+j]=mod(m1[rows[i]][cols[j]]-m0[rows[i]][cols[j]]);}
 }
 int rank=0;
 for(int col=0;col<4;col++){
  int k=rank;while(k<8&&!r[k][col])k++;if(k==8)continue;std::swap(r[k],r[rank]);I inv=powm(r[rank][col],prime-2);
  for(auto&v:r[rank])v=v*inv%prime;
  for(int i=0;i<8;i++)if(i!=rank){I q=r[i][col];for(int j=col;j<12;j++)r[i][j]=mod(r[i][j]-q*r[rank][j]);}rank++;
 }
 Poly poly{};if(rank!=4)return poly;Poly values{};
 for(int y=0;y<5;y++){
  std::vector<std::vector<I>> q(4,std::vector<I>(4));for(int i=0;i<4;i++)for(int j=0;j<4;j++)q[i][j]=mod(r[i+4][j+4]+y*r[i+4][j+8]);values[y]=determinant(q);
 }
 Poly falling={1,0,0,0,0};I fact=1;
 for(int degree=0;degree<=4;degree++){
  I scale=values[0]*powm(fact,prime-2)%prime;for(int j=0;j<=degree;j++)poly[j]=mod(poly[j]+scale*falling[j]);
  for(int i=0;i<4-degree;i++)values[i]=mod(values[i+1]-values[i]);
  Poly next{};for(int j=0;j<=degree&&j<4;j++){next[j]=mod(next[j]-degree*falling[j]);next[j+1]=mod(next[j+1]+falling[j]);}falling=next;fact=fact*(degree+1)%prime;
 }return poly;
}
I resultant(const Poly& f,const Poly& g,int df,int dg){
 std::vector<std::vector<I>> s(df+dg,std::vector<I>(df+dg));
 for(int row=0;row<dg;row++)for(int j=0;j<=df;j++)s[row][row+j]=f[df-j];
 for(int row=0;row<df;row++)for(int j=0;j<=dg;j++)s[dg+row][row+j]=g[dg-j];
 return determinant(s);
}
