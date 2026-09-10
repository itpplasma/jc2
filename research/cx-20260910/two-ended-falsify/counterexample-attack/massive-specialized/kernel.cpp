// Independently implemented exact modular tail-minor sieve. No external code.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using I=std::int64_t;
constexpr I prime=65521;
I mod(I x){x%=prime;return x<0?x+prime:x;}
I powm(I a,I b){I r=1;for(;b;b>>=1,a=a*a%prime)if(b&1)r=r*a%prime;return r;}
const int hs[8]={1,2,4,5,6,7,8,0};
struct Compiler {
 int alpha,beta,n,m,rows; std::vector<std::vector<std::vector<I>>> weights;
 Compiler(int a,int b):alpha(a),beta(b),n(6*b),m(9*b),rows(b-1){
  weights.resize(8);
  for(int h=0;h<8;h++){
   int K=m-beta*hs[h]+rows; I exponent=mod((9-hs[h])*powm(6,prime-2));
   weights[h].resize(K+1);
   for(int k=1;k<=K;k++){
    weights[h][k].resize(std::min(k,n)+1);
    for(int j=1;j<=std::min(k,n);j++)weights[h][k][j]=mod(mod((exponent+1)*j-k)*powm(k,prime-2));
   }
  }
 }
 std::vector<I> coefficients(int a,int b,const std::array<int,6>& c,int sx,int sy) const {
  std::vector<I> f(n+1); f[0]=1;
  for(int p=0;p<6;p++){
   std::vector<I> g(n+1);
   for(int j=0;j<=p*beta;j++)if(f[j]){
    g[j]=mod(g[j]+f[j]);g[j+alpha]=mod(g[j+alpha]+b*f[j]);g[j+beta]=mod(g[j+beta]+a*f[j]);
   }f.swap(g);
  }
  for(int r=0;r<6;r++)f[r+2]=mod(f[r+2]+c[r]);
  f[n]=mod(f[n]+sx);f[n-1]=mod(f[n-1]+sy);return f;
 }
 std::vector<std::vector<I>> matrix(const std::vector<I>& f)const {
  std::vector<std::vector<I>> mat(rows,std::vector<I>(8));
  for(int h=0;h<8;h++){
   int K=m-beta*hs[h]+rows;std::vector<I> v(K+1);v[0]=1;
   for(int k=1;k<=K;k++){
    I sum=0;for(int j=1;j<=std::min(k,n);j++)sum+=weights[h][k][j]*f[j]*v[k-j];
    v[k]=sum%prime;
   }
   for(int l=1;l<=rows;l++)mat[l-1][h]=v[m-beta*hs[h]+l];
  }return mat;
 }
};
int rank(std::vector<std::vector<I>> a, unsigned* mask=nullptr){
 std::vector<int> ids(a.size());for(int i=0;i<(int)a.size();i++)ids[i]=i;unsigned selected=0;
 int r=0;for(int col=0;col<8&&r<(int)a.size();col++){
  int k=r;while(k<(int)a.size()&&!a[k][col])k++;if(k==(int)a.size())continue;
  std::swap(a[k],a[r]);std::swap(ids[k],ids[r]);selected|=1u<<ids[r];I iv=powm(a[r][col],prime-2);
  for(int j=col;j<8;j++)a[r][j]=a[r][j]*iv%prime;
  for(int i=r+1;i<(int)a.size();i++)if(a[i][col]){I q=a[i][col];for(int j=col;j<8;j++)a[i][j]=mod(a[i][j]-q*a[r][j]);}r++;
 }if(mask)*mask=selected;return r;
}
constexpr std::uint64_t high_count=531441, cell_count=high_count*33*17;
std::array<int,6> decode(std::uint64_t high){std::array<int,6> c;for(auto&v:c){v=int(high%9)-4;high/=9;}return c;}
int main(int argc,char**argv){
 if(argc<7){std::cerr<<"usage: kernel alpha beta a b start end [dump]\n";return 2;}
 int alpha=std::stoi(argv[1]),beta=std::stoi(argv[2]),a=std::stoi(argv[3]),b=std::stoi(argv[4]);
 std::uint64_t start=std::stoull(argv[5]),end=std::stoull(argv[6]);
 if(start>end||end>cell_count||!((alpha==5||alpha==7)&&(beta==9||beta==11))||std::abs(a)!=1||std::abs(b)!=1)return 2;
 std::ofstream cert;if(argc>7&&std::string(argv[7])!="dump")cert.open(argv[7],std::ios::binary);
 Compiler compiler(alpha,beta);auto t=std::chrono::steady_clock::now();std::uint64_t excluded=0,survived=0;
 for(std::uint64_t id=start;id<end;id++){
  auto c=decode(id%high_count);auto low=id/high_count;int sx=int(low%33)-16,sy=int(low/33)-8;
  auto mat=compiler.matrix(compiler.coefficients(a,b,c,sx,sy));unsigned mask=0;int rr=rank(mat,&mask);
  if(cert){std::uint16_t record=rr==8?mask:0;char raw[2]={char(record&255),char(record>>8)};cert.write(raw,2);}
  if(argc>7&&std::string(argv[7])=="dump"){std::cout<<"{\"cell\":"<<id<<",\"rank\":"<<rr<<",\"matrix\":[";for(size_t i=0;i<mat.size();i++){if(i)std::cout<<',';std::cout<<'[';for(int j=0;j<8;j++){if(j)std::cout<<',';std::cout<<mat[i][j];}std::cout<<']';}std::cout<<"]}\n";}
  if(rr==8)excluded++;else{survived++;std::cout<<"{\"event\":\"MODULAR_SURVIVOR_CELL\",\"cell\":"<<id<<",\"rank\":"<<rr<<"}\n";std::cout.flush();}
  if((id-start+1)%10000==0)std::cerr<<"{\"event\":\"progress\",\"next\":"<<id+1<<",\"excluded_cells\":"<<excluded<<",\"survivor_cells\":"<<survived<<"}\n";
 }
 double secs=std::chrono::duration<double>(std::chrono::steady_clock::now()-t).count();
 std::cerr<<"{\"event\":\"complete\",\"start\":"<<start<<",\"end\":"<<end<<",\"excluded_cells\":"<<excluded<<",\"survivor_cells\":"<<survived<<",\"seconds\":"<<secs<<"}\n";
}
