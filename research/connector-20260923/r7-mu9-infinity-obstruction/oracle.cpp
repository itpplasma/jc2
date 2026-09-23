// Independent oracle: no Hurwitz quotient or root-canonicalization code.
// Enumerate alternating length-3 cusp relations directly, then every third
// 4-cycle. Check transitivity, boundary cycles, and rotation periods.
#include <algorithm>
#include <array>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using P=std::array<int,9>;
P identity(){P p{};std::iota(p.begin(),p.end(),0);return p;}
P times(const P&a,const P&b){P p{};for(int i=0;i<9;i++)p[i]=a[b[i]];return p;}
P inverse(const P&a){P p{};for(int i=0;i<9;i++)p[a[i]]=i;return p;}
P cycle(std::array<int,4>c){P p=identity();for(int i=0;i<4;i++)p[c[i]]=c[(i+1)%4];return p;}
using T=std::array<P,3>;
T rotate(T t){P A=t[0],B=t[1],C=t[2];P tail=times(B,C);return T{B,C,times(inverse(tail),times(A,tail))};}
bool transitive(const T&t){std::array<bool,9> seen{};seen[0]=true;std::vector<int> q{0};for(size_t k=0;k<q.size();k++)for(const auto&g:t)if(!seen[g[q[k]]]){seen[g[q[k]]]=true;q.push_back(g[q[k]]);}return q.size()==9;}
std::vector<int> type(const P&p){std::array<bool,9>seen{};std::vector<int>r;for(int i=0;i<9;i++)if(!seen[i]){int j=i,n=0;do{seen[j]=true;n++;j=p[j];}while(j!=i);r.push_back(n);}std::sort(r.begin(),r.end());return r;}
void need(bool b,const char*msg){if(!b)throw std::runtime_error(msg);}
int main(){
 std::vector<P> all;
 for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)for(int k=j+1;k<9;k++)for(int l=k+1;l<9;l++){
  std::array<int,3>z{j,k,l};do{all.push_back(cycle({i,z[0],z[1],z[2]}));}while(std::next_permutation(z.begin(),z.end()));
 }
 need(all.size()==756,"4-cycle enumeration");P a=cycle({0,1,2,3});int pairs=0,triples=0;std::array<int,19>periods{};
 for(const auto&b:all){int u=0;for(int i=0;i<9;i++)u+=(a[i]!=i||b[i]!=i);
  if(u!=6||times(times(a,b),a)!=times(b,times(a,b)))continue;
  pairs++;P ab=times(a,b);need(type(ab)==std::vector<int>({1,1,1,3,3}),"6a product");
  for(const auto&c:all){T t{a,b,c};if(!transitive(t))continue;triples++;
   need(type(times(ab,c))==std::vector<int>({3,6}),"infinity cycle splice");
   T v=t;for(int d=1;d<=18;d++){v=rotate(v);if(v==t){periods[d]++;need(d%3==0,"nondivisible trigonal degree survived");}}
   need(v==t,"18-period control");
  }
 }
 need(pairs==40&&triples==1440,"enumeration counts");
 std::cout<<"4-cycles=756, type6a pairs=40, transitive type6a triples=1440\n";
 std::cout<<"All boundary products have cycle type (6,3); nonmultiples of 3: no fixed triples\n";
 for(int d=1;d<=18;d++)if(periods[d])std::cout<<"rotation power "<<d<<": "<<periods[d]<<" fixed triples\n";
 std::cout<<"PASS\n";
}
