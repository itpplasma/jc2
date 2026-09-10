// Finite-field coordinate-plane charts; exact polynomial compatibility, no MCMC.
#include "frozen_intersection.hpp"
#include <csignal>
volatile std::sig_atomic_t stop_requested=0;
void stop(int){stop_requested=1;}
int degree(Poly a){for(int j=4;j>=0;j--)if(a[j])return j;return -1;}
Poly gcd_poly(Poly a,Poly b){while(degree(b)>=0){int db=degree(b);I iv=powm(b[db],prime-2);while(degree(a)>=db){int da=degree(a);I v=a[da]*iv%prime;for(int j=0;j<=db;j++)a[j+da-db]=mod(a[j+da-db]-v*b[j]);}std::swap(a,b);}int d=degree(a);if(d>=0){I iv=powm(a[d],prime-2);for(auto&v:a)v=v*iv%prime;}return a;}
struct Record{int code;Poly f,g,common;};
struct Evaluator{
 Compiler c;int a,b;
 Evaluator(int config):c(config/4<2?5:7,config/4%2?11:9),a(config%4<2?-1:1),b(config%2?1:-1){
 c.rows=c.beta+1;for(int h=0;h<8;h++){int old=c.weights[h].size(),K=c.m-c.beta*hs[h]+c.rows;I exponent=mod((9-hs[h])*powm(6,prime-2));c.weights[h].resize(K+1);for(int k=old;k<=K;k++){c.weights[h][k].resize(std::min(k,c.n)+1);for(int j=1;j<=std::min(k,c.n);j++)c.weights[h][k][j]=mod(mod((exponent+1)*j-k)*powm(k,prime-2));}}
 }
 Record eval(const std::array<int,6>& high){auto m0=c.matrix(c.coefficients(a,b,high,0,0)),m1=c.matrix(c.coefficients(a,b,high,0,1));Record r{};r.f=pencil(m0,m1,{0,1,2,3,4,5,6,7});r.g=pencil(m0,m1,{0,1,2,3,4,5,6,c.beta});
 // Proven sector degree bounds; retain all genuine leading-degree drops.
 if(resultant(r.f,r.g,c.beta==11?3:4,4)){r.code=0;return r;}
 r.common=gcd_poly(r.f,r.g);int d=degree(r.common);r.code=d<0?2:d==0?3:1;return r;}
};
void poly_json(Poly p){std::cout<<'[';for(int j=0;j<5;j++){if(j)std::cout<<',';std::cout<<p[j];}std::cout<<']';}
void record_json(const Record&r){std::cout<<"\"code\":"<<r.code<<",\"first\":";poly_json(r.f);std::cout<<",\"second\":";poly_json(r.g);std::cout<<",\"common\":";poly_json(r.common);}
int main(int argc,char**argv){
 if(argc<2)return 2;
 if(std::string(argv[1])=="eval"){
 if(argc!=9)return 2;int config=std::stoi(argv[2]);if(config<0||config>=16)return 2;Evaluator e(config);std::array<int,6> h;for(int i=0;i<6;i++)h[i]=mod(std::stoll(argv[i+3]));auto r=e.eval(h);std::cout<<'{';record_json(r);std::cout<<"}\n";return 0;}
 // CONFIG PLANE START END SECONDS BITMAP; ids enumerate (F_p^*)^2.
 if(argc!=7)return 2;int config=std::stoi(argv[1]),plane=std::stoi(argv[2]);std::uint64_t start=std::stoull(argv[3]),end=std::stoull(argv[4]);int seconds=std::stoi(argv[5]);std::uint64_t domain=(prime-1)*(prime-1);
 if(config<0||config>=16||plane<0||plane>=15||start>end||end>domain||seconds<1||seconds>1800)return 2;
 int left=0,right=1,idx=0;for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)if(idx++==plane){left=i;right=j;}
 std::ofstream bitmap(argv[6],std::ios::binary);if(!bitmap)return 2;Evaluator evaluator(config);auto begun=std::chrono::steady_clock::now();auto elapsed=[&](){return std::chrono::duration<double>(std::chrono::steady_clock::now()-begun).count();};std::uint64_t counts[4]={0,0,0,0},next=start,sampled[4]={0,0,0,0};unsigned char byte=0;int packed=0;std::signal(SIGTERM,stop);std::signal(SIGINT,stop);
 for(;next<end&&!stop_requested;next++){
 if((next-start)%4096==0&&elapsed()>=seconds)break;
 std::array<int,6> high{};high[left]=1+next/(prime-1);high[right]=1+next%(prime-1);auto r=evaluator.eval(high);counts[r.code]++;byte|=r.code<<(2*packed++);if(packed==4){bitmap.put(char(byte));byte=0;packed=0;}
 if(r.code&&sampled[r.code]<16){sampled[r.code]++;std::cout<<"{\"event\":\"MODULAR_CHART_SAMPLE\",\"id\":"<<next<<",\"high\":[";for(int j=0;j<6;j++){if(j)std::cout<<',';std::cout<<high[j];}std::cout<<"],";record_json(r);std::cout<<"}\n"<<std::flush;}
 if((next-start+1)%1048576==0){bitmap.flush();std::cout<<"{\"event\":\"checkpoint\",\"next\":"<<next+1<<",\"seconds\":"<<elapsed()<<"}\n"<<std::flush;}
 }
 if(packed)bitmap.put(char(byte));bitmap.flush();std::cout<<"{\"event\":\"complete\",\"prime\":"<<prime<<",\"config\":"<<config<<",\"plane\":"<<plane<<",\"coordinates\":["<<left<<','<<right<<"],\"start\":"<<start<<",\"next\":"<<next<<",\"requested_end\":"<<end<<",\"visited\":"<<next-start<<",\"domain_exhausted\":"<<(next==domain&&start==0?"true":"false")<<",\"interval_complete\":"<<(next==end?"true":"false")<<",\"counts\":[";for(int j=0;j<4;j++){if(j)std::cout<<',';std::cout<<counts[j];}std::cout<<"],\"seconds\":"<<elapsed()<<"}\n";
}
