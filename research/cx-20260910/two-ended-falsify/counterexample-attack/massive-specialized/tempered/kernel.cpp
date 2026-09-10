// Repository algebra reused verbatim by build.py; stochastic policy is new.
#include "frozen_intersection.hpp"
#include <random>
#include <unordered_set>
#include <map>
#include <numeric>
#include <cmath>
#include <sstream>
#include <csignal>
volatile std::sig_atomic_t stopped=0;
void halt(int){stopped=1;}
struct Rational{int n=0,d=1;void normalize(){int g=std::gcd(std::abs(n),d);n/=g;d/=g;}};
using State=std::array<Rational,6>;
std::string key(const State& s){std::ostringstream o;for(auto x:s)o<<x.n<<'/'<<x.d<<',';return o.str();}
void json_state(const State&s){std::cout<<'[';for(int i=0;i<6;i++){if(i)std::cout<<',';std::cout<<'"'<<s[i].n<<'/'<<s[i].d<<'"';}std::cout<<']';}
bool old_box(const State&s){for(auto x:s)if(x.d!=1||std::abs(x.n)>4)return false;return true;}
int degree(Poly a){for(int j=4;j>=0;j--)if(a[j])return j;return -1;}
int gc(Poly a,Poly b){while(degree(b)>=0){int db=degree(b);I iv=powm(b[db],prime-2);while(degree(a)>=db){int da=degree(a);I v=a[da]*iv%prime;for(int j=0;j<=db;j++)a[j+da-db]=mod(a[j+da-db]-v*b[j]);}std::swap(a,b);}return degree(a);}
struct Score{int r0,r1,g,energy;Poly f,h;};
struct Evaluator{
 Compiler c;int a,b;
 Evaluator(int alpha,int beta,int aa,int bb):c(alpha,beta),a(aa),b(bb){
 c.rows=beta+1;for(int h=0;h<8;h++){int old=c.weights[h].size(),K=c.m-beta*hs[h]+c.rows;I exponent=mod((9-hs[h])*powm(6,prime-2));c.weights[h].resize(K+1);for(int k=old;k<=K;k++){c.weights[h][k].resize(std::min(k,c.n)+1);for(int j=1;j<=std::min(k,c.n);j++)c.weights[h][k][j]=mod(mod((exponent+1)*j-k)*powm(k,prime-2));}}
 }
 Score eval(const State&s){std::array<int,6> v{};for(int i=0;i<6;i++)v[i]=mod(s[i].n)*powm(s[i].d,prime-2)%prime;auto m0=c.matrix(c.coefficients(a,b,v,0,0)),m1=c.matrix(c.coefficients(a,b,v,0,1));Score q{};q.r0=rank(m0);q.r1=rank(m1);q.f=pencil(m0,m1,{0,1,2,3,4,5,6,7});q.h=pencil(m0,m1,{0,1,2,3,4,5,6,c.beta});q.g=gc(q.f,q.h);q.energy=32-4*(q.g<0?5:q.g)-(8-q.r0)-(8-q.r1);return q;}
};
void score_json(const Score&q){std::cout<<"\"rank_sy0\":"<<q.r0<<",\"rank_sy1\":"<<q.r1<<",\"gcd_degree\":"<<q.g<<",\"energy\":"<<q.energy<<",\"first\":[";for(int i=0;i<5;i++){if(i)std::cout<<',';std::cout<<q.f[i];}std::cout<<"],\"second\":[";for(int i=0;i<5;i++){if(i)std::cout<<',';std::cout<<q.h[i];}std::cout<<']';}
int main(int argc,char**argv){
 if(argc<2)return 2;
 if(std::string(argv[1])=="eval"){
 if(argc!=12)return 2;Evaluator e(std::stoi(argv[2]),std::stoi(argv[3]),std::stoi(argv[4]),std::stoi(argv[5]));State s;for(int i=0;i<6;i++){std::string t=argv[6+i];auto slash=t.find('/');s[i]={std::stoi(t.substr(0,slash)),slash==std::string::npos?1:std::stoi(t.substr(slash+1))};if(s[i].d<=0||s[i].d%prime==0)return 2;s[i].normalize();}auto q=e.eval(s);std::cout<<'{';score_json(q);std::cout<<"}\n";return 0;}
 // run CONFIG SEED SECONDS MAX_STATES PLATEAU_WINDOW OUTPUT_VISITS
 if(argc!=8)return 2;int config=std::stoi(argv[1]);auto seed=std::stoull(argv[2]);int seconds=std::stoi(argv[3]);std::uint64_t limit=std::stoull(argv[4]),plateau=std::stoull(argv[5]);std::ofstream visits(argv[6]);int numerator_bound=std::stoi(argv[7]);
 if(config<0||config>=16||seconds<1||seconds>600||limit<8||plateau<8||numerator_bound<7||!visits)return 2;
 int sector=config/4,sign=config%4;Evaluator e(sector<2?5:7,sector%2?11:9,sign<2?-1:1,sign%2?1:-1);std::mt19937_64 rng(seed);std::uniform_real_distribution<double> unit(0,1);const double temp[4]={0.25,1,4,16};State states[4];Score scores[4];std::unordered_set<std::string> seen;std::map<int,std::uint64_t> hist;std::uint64_t proposals=0,accepted=0,swaps=0,duplicates=0,old=0,events=0;auto begin=std::chrono::steady_clock::now();std::string reason="budget";
 auto elapsed=[&](){return std::chrono::duration<double>(std::chrono::steady_clock::now()-begin).count();};
 auto record=[&](const State&s,const Score&q){auto k=key(s);seen.insert(k);hist[q.energy]++;visits<<seen.size()<<'\t'<<k<<'\t'<<q.r0<<','<<q.r1<<','<<q.g<<'\n';if(q.g!=0||q.r0<8||q.r1<8){events++;std::cout<<"{\"event\":\"MODULAR_EXCEPTION\",\"visited\":"<<seen.size()<<",\"high\":";json_state(s);std::cout<<',';score_json(q);std::cout<<"}\n"<<std::flush;}};
 for(int chain=0;chain<4;chain++){for(int j=0;j<6;j++){states[chain][j]={int(rng()%(2*numerator_bound+1))-numerator_bound,int(2+rng()%6)};states[chain][j].normalize();}if(old_box(states[chain]))states[chain][0]={1,2};scores[chain]=e.eval(states[chain]);record(states[chain],scores[chain]);}
 std::signal(SIGTERM,halt);std::signal(SIGINT,halt);
 while(!stopped&&elapsed()<seconds&&seen.size()<limit){int chain=proposals%4;State trial=states[chain];int j=rng()%6;int mode=rng()%10;if(mode<6){trial[j].n+=rng()%2?1:-1;trial[j].n=std::clamp(trial[j].n,-numerator_bound,numerator_bound);}else if(mode<8){trial[j].d=2+rng()%6;}else{for(auto&x:trial){x={int(rng()%(2*numerator_bound+1))-numerator_bound,int(2+rng()%6)};x.normalize();}}trial[j].normalize();proposals++;if(old_box(trial)){old++;continue;}if(seen.count(key(trial))){duplicates++;continue;}auto q=e.eval(trial);record(trial,q);double de=q.energy-scores[chain].energy;if(de<=0||unit(rng)<std::exp(-de/temp[chain])){states[chain]=trial;scores[chain]=q;accepted++;}if(proposals%32==0){int k=rng()%3;double loga=(1/temp[k]-1/temp[k+1])*(scores[k].energy-scores[k+1].energy);if(loga>=0||std::log(unit(rng))<loga){std::swap(states[k],states[k+1]);std::swap(scores[k],scores[k+1]);swaps++;}}
 if(seen.size()%1024==0){visits.flush();std::cout<<"{\"event\":\"checkpoint\",\"visited\":"<<seen.size()<<",\"seconds\":"<<elapsed()<<"}\n"<<std::flush;}
 if(seen.size()>=plateau){std::uint64_t peak=0;for(auto [k,n]:hist)peak=std::max(peak,n);if(double(peak)/seen.size()>=0.999){reason="FLAT_EXACT_SCORE_STOP";break;}}
 }
 if(stopped)reason="SIGNAL_STOP";std::cout<<"{\"event\":\"complete\",\"reason\":\""<<reason<<"\",\"visited\":"<<seen.size()<<",\"proposals\":"<<proposals<<",\"accepted\":"<<accepted<<",\"swaps\":"<<swaps<<",\"duplicates\":"<<duplicates<<",\"closed_box_skipped\":"<<old<<",\"modular_exceptions\":"<<events<<",\"seconds\":"<<elapsed()<<",\"energy_histogram\":{";bool first=true;for(auto [k,n]:hist){if(!first)std::cout<<',';first=false;std::cout<<'"'<<k<<"\":"<<n;}std::cout<<"}}\n"<<std::flush;
}
