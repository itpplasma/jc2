#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <chrono>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
int rad;
bool full_macaulay=false, lex_order=false, direct_koszul=false;
struct K {
 mpq_class a,b;
 K(long v=0):a(v),b(0){}
 K(mpq_class x,mpq_class y):a(x),b(y){}
 bool zero()const{return a==0 && b==0;}
 K operator-()const{return K(-a,-b);}
 friend K operator+(const K&x,const K&y){return K(x.a+y.a,x.b+y.b);}
 friend K operator-(const K&x,const K&y){return K(x.a-y.a,x.b-y.b);}
 friend K operator*(const K&x,const K&y){return K(x.a*y.a+rad*x.b*y.b,x.a*y.b+x.b*y.a);}
 friend K operator/(const K&x,const K&y){mpq_class n=y.a*y.a-rad*y.b*y.b; if(n==0)throw runtime_error("zero divisor");return K((x.a*y.a-rad*x.b*y.b)/n,(x.b*y.a-x.a*y.b)/n);}
 bool operator==(const K&y)const{return a==y.a&&b==y.b;}
};
using M=vector<int>;
using P=map<M,K>;
int nv;
M one(){return M(nv,0);}
void add(P&p,const M&m,const K&v){if(v.zero())return;auto it=p.find(m);if(it==p.end())p.emplace(m,v);else{it->second=it->second+v;if(it->second.zero())p.erase(it);}}
P cn(K v){P p;add(p,one(),v);return p;}
P operator+(P a,const P&b){for(auto&[m,v]:b)add(a,m,v);return a;}
P operator-(P a,const P&b){for(auto&[m,v]:b)add(a,m,-v);return a;}
P operator*(const P&a,const P&b){P p;for(auto&[m,v]:a)for(auto&[n,w]:b){M z=m;for(int i=0;i<nv;i++)z[i]+=n[i];add(p,z,v*w);}return p;}
P operator*(const P&a,const K&k){P p;for(auto&[m,v]:a)add(p,m,v*k);return p;}
P operator/(const P&a,const K&k){return a*(K(1)/k);}
using Y=vector<P>;
P cf(const Y&a,int r){return r>=0&&r<(int)a.size()?a[r]:P{};}
P pc(const Y&a,const Y&b,int r){P p;for(int i=max(0,r-(int)b.size()+1);i<(int)a.size()&&i<=r;i++)p=p+a[i]*b[r-i];return p;}
Y conv(const Y&a,const Y&b){Y y(a.size()+b.size()-1);for(int i=0;i<(int)a.size();i++)for(int j=0;j<(int)b.size();j++)y[i+j]=y[i+j]+a[i]*b[j];return y;}
Y ypadd(Y a,const Y&b,int shift=0,K scale=K(1)){if(a.size()<b.size()+shift)a.resize(b.size()+shift);for(int i=0;i<(int)b.size();i++)a[i+shift]=a[i+shift]+b[i]*scale;return a;}
Y yscale(Y a,K k){for(auto&p:a)p=p*k;return a;}
Y deriv(Y a){if(a.empty())return {};Y o(a.size()-1);for(int i=1;i<(int)a.size();i++)o[i-1]=a[i]*K(i);return o;}
struct Model {int d;vector<int>w;vector<P>x;vector<P>f;P b;Y L,Q;};
Model build(int d){
 rad=3*d;nv=d-1;Model m;m.d=d;for(int i=1;i<=d-2;i++)m.w.push_back(i);m.w.push_back(d);
 for(int i=0;i<nv;i++){M e=one();e[i]=1;m.x.push_back(P{{e,K(1)}});}P c=m.x.back();
 m.Q.resize(d+1);m.Q[0]=cn(K(1));for(int i=0;i<nv;i++)m.Q[m.w[i]]=m.x[i];
 Y Q2=conv(m.Q,m.Q),Q3=conv(Q2,m.Q),Q4=conv(Q2,Q2);int k=6-8*d;
 K lam=(K(3)+K(mpq_class(0),mpq_class(2)))/K(12-16*d);m.L={cn(lam)};
 for(int r=1;r<2*d;r++){
  P h=pc(m.L,m.L,r)*K(k+2*r)-pc(m.L,Q2,r)*K(3)+c*pc(m.L,m.Q,r-d)*K(3)+cf(Q4,r)*K(mpq_class(3,8),0)-c*cf(Q3,r-d)*K(mpq_class(3,4),0);
  K pivot=r<2*d-1?K(2*k+4*r)*lam-K(3):K(k)*lam-K(mpq_class(3,2),0);
  m.L.push_back(h*(-K(1))/pivot);
 }
 m.b=m.L.back();m.L.push_back(c*c*K(mpq_class(-1,4),0));P aa=m.L[2*d-2];
 P mu1=c*aa*K(mpq_class(-1,3),0),mu0=m.b*aa*K(mpq_class(1,3),0);
 Y LL=conv(m.L,m.L),LQ2=conv(m.L,Q2),LQ=conv(m.L,m.Q),E;
 for(int r=0;r<=4*d;r++){
  P e=cf(LL,r)*K(k+2*r)-cf(LQ2,r)*K(3)+c*cf(LQ,r-d)*K(3)-m.b*cf(m.L,r-(2*d-1))*K(2)+cf(Q4,r)*K(mpq_class(3,8),0)-c*cf(Q3,r-d)*K(mpq_class(3,4),0)+m.b*cf(Q2,r-(2*d-1))*K(mpq_class(3,2),0)-mu1*cf(m.Q,r-(3*d-2))*K(3);
  if(r==4*d-3)e=e+mu0*K(6);E.push_back(e);
  if(r>=2*d&&r<=4*d-4)m.f.push_back(e);else if(!e.empty())throw runtime_error("outside residual window");
 }
 // Independent original square, in ASCENDING y powers, with direct derivative.
 Y q(m.Q.rbegin(),m.Q.rend()),a(m.L.rbegin(),m.L.rend());
 Y qq=conv(q,q),U=yscale(q,K(mpq_class(1,4),0));for(auto&p:U)p=p*c;U=ypadd(U,Y{m.b},1,K(mpq_class(-1,6),0));
 Y T=ypadd(ypadd(a,qq,0,K(mpq_class(-1,4),0)),U);
 Y oracle=yscale(conv(T,T),K(6));oracle=ypadd(oracle,conv(a,deriv(a)),1,K(-4));oracle=ypadd(oracle,conv(U,U),0,K(-6));
 Y bqq=qq;for(auto&p:bqq)p=p*m.b;oracle=ypadd(oracle,bqq,1);
 Y mq=q;for(auto&p:mq)p=p*mu1;oracle=ypadd(oracle,mq,2,K(-3));oracle=ypadd(oracle,Y{mu0},3,K(6));
 for(int i=0;i<=4*d;i++)if(cf(oracle,i)!=E[4*d-i])throw runtime_error("square oracle mismatch");
 for(int j=0;j<(int)m.f.size();j++)for(auto&[e,v]:m.f[j])if(inner_product(e.begin(),e.end(),m.w.begin(),0)!=2*d+j)throw runtime_error("weight mismatch");
 cerr<<"original-square and weight oracle PASS d="<<d<<"\n";return m;
}
using Row=map<int,K>;
void radd(Row&r,int i,K x){if(x.zero())return;auto it=r.find(i);if(it==r.end())r.emplace(i,x);else{it->second=it->second+x;if(it->second.zero())r.erase(it);}}
struct Ech {
 map<int,Row> p;
 void insert(Row r){while(!r.empty()){
  int i=r.begin()->first;K v=r.begin()->second;auto it=p.find(i);
  if(it==p.end()){for(auto&[j,x]:r)x=x/v;p.emplace(i,move(r));return;}
  r.erase(i);for(auto&[j,x]:it->second)if(j!=i)radd(r,j,-v*x);
 }}
 void reduced(){for(auto it=p.rbegin();it!=p.rend();++it){auto&r=it->second;vector<int> q;for(auto&[j,v]:r)if(j>it->first&&p.count(j))q.push_back(j);for(int j:q){auto ri=r.find(j);if(ri==r.end())continue;K v=ri->second;r.erase(ri);for(auto&[k,x]:p.at(j))if(k!=j)radd(r,k,-v*x);}}}
};
vector<M> mons(const vector<int>&w,int t){vector<M> out;if(t<0)return out;M m(w.size());auto f=[&](auto&&f,int i,int s)->void{if(i==(int)w.size()){if(!s)out.push_back(m);return;}for(int j=0;j*w[i]<=s;j++){m[i]=j;f(f,i+1,s-j*w[i]);}};f(f,0,t);sort(out.begin(),out.end(),[](const M&a,const M&b){if(lex_order)return a>b;return lexicographical_compare(a.rbegin(),a.rend(),b.rbegin(),b.rend());});return out;}
struct Space{int generators=0;vector<M>mon;map<M,int>idx;Ech e;vector<int>bas;map<int,int>bi;};
struct Quot {
 Model m;int bound;map<int,Space>spaces;map<pair<int,int>,vector<Row>>mult;
 Quot(int d,int s):m(build(d)),bound(s){}
 Space&space(int t){if(spaces.count(t))return spaces.at(t);Space S;if(t<0||t>bound+(int)m.w.back()){return spaces.emplace(t,move(S)).first->second;}
  S.mon=mons(m.w,t);for(int i=0;i<(int)S.mon.size();i++)S.idx[S.mon[i]]=i;
  if(full_macaulay){
   for(int j=0;j<(int)m.f.size();j++)for(auto&a:mons(m.w,t-(2*m.d+j))){Row r;for(auto&[b,v]:m.f[j]){M mm=a;for(int k=0;k<nv;k++)mm[k]+=b[k];r[S.idx.at(mm)]=v;}S.e.insert(move(r));}
  }else{
   // Exact induction: I_t=sum x_i I_(t-w_i) + span of original rows of weight t.
   for(int v=0;v<nv;v++)if(t>=m.w[v]){auto&B=space(t-m.w[v]);for(auto&[pivot,row]:B.e.p){Row r;for(auto&[j,x]:row){M mm=B.mon[j];mm[v]++;r[S.idx.at(mm)]=x;}S.e.insert(move(r));}}
   if(t>=2*m.d&&t<=4*m.d-4){int before=S.e.p.size();Row r;for(auto&[b,v]:m.f[t-2*m.d])r[S.idx.at(b)]=v;S.e.insert(move(r));S.generators=S.e.p.size()-before;}
  }
  if(full_macaulay&&t>=2*m.d&&t<=4*m.d-4){Ech lower;
   for(int v=0;v<nv;v++)if(t>=m.w[v]){auto&B=space(t-m.w[v]);for(auto&[pivot,row]:B.e.p){Row r;for(auto&[j,x]:row){M mm=B.mon[j];mm[v]++;r[S.idx.at(mm)]=x;}lower.insert(move(r));}}
   S.generators=S.e.p.size()-lower.p.size();
  }
  S.e.reduced();for(int i=0;i<(int)S.mon.size();i++)if(!S.e.p.count(i)){S.bi[i]=S.bas.size();S.bas.push_back(i);}
  return spaces.emplace(t,move(S)).first->second;
 }
 vector<Row>&mul(int t,int v){auto key=make_pair(t,v);if(mult.count(key))return mult.at(key);auto&A=space(t);vector<Row>out(A.bas.size());int wt=v<nv?m.w[v]:2*m.d-1;P g=v<nv?m.x[v]:m.b;if(t+wt>bound)return mult.emplace(key,move(out)).first->second;auto&B=space(t+wt);
  for(int j=0;j<(int)A.bas.size();j++)for(auto&[e,co]:g){M z=e;for(int k=0;k<nv;k++)z[k]+=A.mon[A.bas[j]][k];int h=B.idx.at(z);if(B.e.p.count(h)){for(auto&[i,vv]:B.e.p.at(h))if(i!=h)radd(out[j],B.bi.at(i),-co*vv);}else radd(out[j],B.bi.at(h),co);}
  return mult.emplace(key,move(out)).first->second;
 }
 int h(int t){if(t<0||t>bound)return 0;return space(t).bas.size();}
};
void arr(ostream&o,const vector<int>&a){o<<"[";for(int i=0;i<(int)a.size();i++){if(i)o<<",";o<<a[i];}o<<"]";}
void dict(ostream&o,const map<int,int>&a){o<<"{";bool first=1;for(auto&[k,v]:a){if(!first)o<<",";first=0;o<<'"'<<k<<"\":"<<v;}o<<"}";}
int main(int argc,char**argv){try{
 for(int j=2;j<argc;j++){string flag=argv[j];if(flag=="--full")full_macaulay=true;else if(flag=="--lex")lex_order=true;else if(flag=="--direct-koszul")direct_koszul=true;else throw runtime_error("unknown flag");}
 int d=argc>1?stoi(argv[1]):4;int s=d==4?14:d==5?21:d==6?30:d==7?39:d==8?49:61;if(d<4||d>9)throw runtime_error("d must be 4..9");
 auto start=chrono::steady_clock::now();Quot Q(d,s);vector<int>H;for(int t=0;t<=s+d;t++){auto&S=Q.space(t);int h=S.bas.size();if(t<=s)H.push_back(h);else if(h)throw runtime_error("unproved stopping bound");cerr<<"H "<<t<<" "<<h<<"\n";}
 vector<map<int,int>>rank(nv+1),ann(nv+1);map<int,int>soc;
 for(int t=0;t<=s;t++){Ech joint;vector<Row>stack(Q.h(t));int off=0;for(int v=0;v<=nv;v++){auto&C=Q.mul(t,v);Ech e;for(auto&r:C)e.insert(r);rank[v][t]=e.p.size();ann[v][t]=Q.h(t)-e.p.size();if(v<nv){for(int j=0;j<(int)C.size();j++)for(auto&[i,x]:C[j])stack[j][off+i]=x;off+=Q.h(t+Q.m.w[v]);}}
  for(auto&r:stack)joint.insert(r);int z=Q.h(t)-joint.p.size();if(z)soc[t]=z;}
 vector<map<int,int>>bet(nv+1);vector<int>tot(nv+1);int sw=accumulate(Q.m.w.begin(),Q.m.w.end(),0);
 for(int t=0;t<=s+sw;t++){
  vector<map<int,pair<int,int>>>blocks(nv+1);vector<int>dim(nv+1),rk(nv+2);
  for(int mask=0;mask<(1<<nv);mask++){int i=__builtin_popcount((unsigned)mask),w=0;for(int j=0;j<nv;j++)if(mask>>j&1)w+=Q.m.w[j];int n=Q.h(t-w);if(n){blocks[i][mask]={dim[i],t-w};dim[i]+=n;}}
  for(int i=1;i<=nv;i++){
   // H_1(Koszul)=I/mI; H_n(Koszul)=Soc(A) shifted by sum(weights).
   if(!direct_koszul){
    if(i==1){rk[i]=Q.h(t)-(t==0);continue;}
    if(i==2){int gen=(t>=2*d&&t<=4*d-4)?Q.space(t).generators:0;rk[i]=dim[1]-rk[1]-gen;continue;}
    if(i==nv){rk[i]=dim[nv]-(soc.count(t-sw)?soc.at(t-sw):0);continue;}
   }
   Ech E;for(auto&[mask,info]:blocks[i]){int u=info.second;vector<Row>cols(Q.h(u));int parity=0;for(int v=0;v<nv;v++)if(mask>>v&1){int dest=mask^(1<<v);if(blocks[i-1].count(dest)){int off=blocks[i-1].at(dest).first;auto&C=Q.mul(u,v);for(int j=0;j<(int)C.size();j++)for(auto&[k,x]:C[j])cols[j][off+k]=parity%2?-x:x;}parity++;}for(auto&r:cols)E.insert(move(r));}rk[i]=E.p.size();}
  for(int i=0;i<=nv;i++){int b=dim[i]-rk[i]-rk[i+1];if(b<0)throw runtime_error("negative Koszul homology");if(b){bet[i][t]=b;tot[i]+=b;}}
  cerr<<"Koszul "<<t<<"\n";
 }
 for(auto&[t,v]:bet[nv])if(soc[t-sw]!=v)throw runtime_error("socle/top Tor mismatch");
 for(auto&[t,v]:soc)if(bet[nv][t+sw]!=v)throw runtime_error("socle/top Tor converse mismatch");
 vector<int>eul=H;for(int w:Q.m.w){vector<int>next(eul.size()+w);for(int i=0;i<(int)eul.size();i++){next[i]+=eul[i];next[i+w]-=eul[i];}eul=next;}
 for(int t=0;t<(int)eul.size();t++){int z=0;for(int i=0;i<=nv;i++)z+=(i%2?-1:1)*(bet[i].count(t)?bet[i][t]:0);if(z!=eul[t])throw runtime_error("Euler mismatch");}
 vector<M>initial;
 for(int t=0;t<=s+d;t++){auto&S=Q.space(t);for(auto&[i,r]:S.e.p){M z=S.mon[i];bool divisible=false;for(auto&e:initial){bool yes=true;for(int v=0;v<nv;v++)if(e[v]>z[v])yes=false;if(yes){divisible=true;break;}}if(!divisible)initial.push_back(z);}}
 vector<vector<int>>power_ranks;vector<map<int,int>>jordan;
 for(int v=0;v<=nv;v++){
  int w=v<nv?Q.m.w[v]:2*d-1;vector<vector<Row>>current(s+1);
  for(int t=0;t<=s;t++){current[t].resize(Q.h(t));for(int j=0;j<Q.h(t);j++)current[t][j][j]=K(1);}
  vector<int>ranks={accumulate(H.begin(),H.end(),0)};
  for(int k=1;k<=s/w+1;k++){int rank=0;
   for(int t=0;t<=s;t++){vector<Row>out(Q.h(t));if(t+k*w<=s){auto&step=Q.mul(t+(k-1)*w,v);for(int j=0;j<Q.h(t);j++)for(auto&[h,x]:current[t][j])for(auto&[i,y]:step[h])radd(out[j],i,x*y);}
    current[t]=move(out);Ech E;for(auto&col:current[t])E.insert(col);rank+=E.p.size();}
   ranks.push_back(rank);if(!rank)break;
  }
  if(ranks.back()!=0)throw runtime_error("nilpotence bound");
  map<int,int>parts;for(int k=1;k<(int)ranks.size();k++){int next=k+1<(int)ranks.size()?ranks[k+1]:0;int number=ranks[k-1]-2*ranks[k]+next;if(number<0)throw runtime_error("Jordan convexity");if(number)parts[k]=number;}
  power_ranks.push_back(ranks);jordan.push_back(parts);
 }
 cout<<"{\"d\":"<<d<<",\"characteristic\":0,\"radicand\":"<<3*d<<",\"weights\":";arr(cout,Q.m.w);cout<<",\"H\":";arr(cout,H);cout<<",\"colength\":"<<accumulate(H.begin(),H.end(),0)<<",\"socle\":";dict(cout,soc);cout<<",\"betti_ranks\":";arr(cout,tot);cout<<",\"graded_betti\":{";for(int i=0;i<=nv;i++){if(i)cout<<",";cout<<'"'<<i<<"\":";dict(cout,bet[i]);}cout<<"},\"multiplication_ranks\":[";for(int i=0;i<=nv;i++){if(i)cout<<",";dict(cout,rank[i]);}cout<<"],\"annihilators\":[";for(int i=0;i<=nv;i++){if(i)cout<<",";dict(cout,ann[i]);}cout<<"],\"initial_ideal\":[";for(int i=0;i<(int)initial.size();i++){if(i)cout<<",";arr(cout,initial[i]);}cout<<"],\"power_ranks\":[";for(int i=0;i<=nv;i++){if(i)cout<<",";arr(cout,power_ranks[i]);}cout<<"],\"jordan_blocks\":[";for(int i=0;i<=nv;i++){if(i)cout<<",";dict(cout,jordan[i]);}cout<<"],\"checks\":[\"original_square\",\"all_weights\",\"finite_stopping_bound\",\"socle_top_Tor\",\"Euler_numerator\"],\"elapsed_seconds\":"<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<"}\n";
 }catch(const exception&e){cerr<<"FAIL "<<e.what()<<"\n";return 1;}}
