// Solve the common-root problem for two early-tail pencils. All arithmetic exact.
#define main frozen_interval_main
#include "kernel.cpp"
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
int main(int argc,char**argv){
 if(argc!=8)return 2;
 int alpha=std::stoi(argv[1]),beta=std::stoi(argv[2]),a=std::stoi(argv[3]),b=std::stoi(argv[4]);
 std::uint64_t start=std::stoull(argv[5]),end=std::stoull(argv[6]);if(start>end||end>high_count||!((alpha==5||alpha==7)&&(beta==9||beta==11))||std::abs(a)!=1||std::abs(b)!=1)return 2;
 Compiler compiler(alpha,beta);compiler.rows=beta+1;
 for(int h=0;h<8;h++){
  int old=compiler.weights[h].size(),K=compiler.m-beta*hs[h]+compiler.rows;I exponent=mod((9-hs[h])*powm(6,prime-2));compiler.weights[h].resize(K+1);
  for(int k=old;k<=K;k++){compiler.weights[h][k].resize(std::min(k,compiler.n)+1);for(int j=1;j<=std::min(k,compiler.n);j++)compiler.weights[h][k][j]=mod(mod((exponent+1)*j-k)*powm(k,prime-2));}
 }
 std::ofstream cert(argv[7],std::ios::binary);if(!cert)return 2;
 auto begun=std::chrono::steady_clock::now();std::uint64_t excluded=0,pending=0,theorem=0;
 for(auto id=start;id<end;id++){
  auto c=decode(id);bool zero=true;for(auto v:c)zero=zero&&v==0;I res=0;
  if(zero){theorem++;}else{
   auto m0=compiler.matrix(compiler.coefficients(a,b,c,0,0)),m1=compiler.matrix(compiler.coefficients(a,b,c,0,1));
   Poly f=pencil(m0,m1,{0,1,2,3,4,5,6,7}),g=pencil(m0,m1,{0,1,2,3,4,5,6,beta});
   res=resultant(f,g,beta==9?4:3,4);
   if(res)excluded++;else{pending++;std::cout<<"{\"event\":\"COMMON_ROOT_SYSTEM\",\"high\":"<<id<<",\"first\":[";for(int j=0;j<5;j++){if(j)std::cout<<',';std::cout<<f[j];}std::cout<<"],\"second\":[";for(int j=0;j<5;j++){if(j)std::cout<<',';std::cout<<g[j];}std::cout<<"]}\n";std::cout.flush();}
  }
  char raw[2]={char(res&255),char(res>>8)};cert.write(raw,2);
 }
 double secs=std::chrono::duration<double>(std::chrono::steady_clock::now()-begun).count();
 std::cerr<<"{\"event\":\"complete\",\"start\":"<<start<<",\"end\":"<<end<<",\"all_complex_low_families_excluded\":"<<excluded<<",\"common_root_systems\":"<<pending<<",\"theorem_skipped\":"<<theorem<<",\"seconds\":"<<secs<<"}\n";
}
