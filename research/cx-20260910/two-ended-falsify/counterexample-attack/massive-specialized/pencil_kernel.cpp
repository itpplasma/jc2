// Solver-first early-tail rank-defect construction. Includes our existing
// coefficient compiler; no external implementation is imported.
#define main frozen_interval_main
#include "kernel.cpp"
#undef main

int main(int argc,char**argv){
 if(argc!=8){std::cerr<<"usage: pencil_kernel alpha beta a b high_start high_end polynomial_records\n";return 2;}
 int alpha=std::stoi(argv[1]),beta=std::stoi(argv[2]),a=std::stoi(argv[3]),b=std::stoi(argv[4]);
 std::uint64_t start=std::stoull(argv[5]),end=std::stoull(argv[6]);
 if(start>end||end>high_count||!((alpha==5||alpha==7)&&(beta==9||beta==11))||std::abs(a)!=1||std::abs(b)!=1)return 2;
 std::ofstream cert(argv[7],std::ios::binary);if(!cert)return 2;
 Compiler compiler(alpha,beta);std::uint64_t roots=0,rank_defects=0,theorem=0;auto t=std::chrono::steady_clock::now();
 for(std::uint64_t id=start;id<end;id++){
  auto c=decode(id);bool zero=true;for(auto v:c)zero=zero&&v==0;
  std::array<I,5> poly={0,0,0,0,0};int fixed_rank=0;
  if(zero){theorem++;}else{
   auto m0=compiler.matrix(compiler.coefficients(a,b,c,0,0));auto m1=compiler.matrix(compiler.coefficients(a,b,c,0,1));
   std::array<std::array<I,12>,8> r{};
   for(int i=0;i<8;i++){
    for(int j=0;j<4;j++)r[i][j]=m0[i][j+3];
    int columns[4]={0,1,2,7};for(int j=0;j<4;j++){r[i][4+j]=m0[i][columns[j]];r[i][8+j]=mod(m1[i][columns[j]]-m0[i][columns[j]]);}
   }
   for(int col=0;col<4;col++){
    int k=fixed_rank;while(k<8&&!r[k][col])k++;if(k==8)continue;
    std::swap(r[k],r[fixed_rank]);I inv=powm(r[fixed_rank][col],prime-2);
    for(auto&v:r[fixed_rank])v=v*inv%prime;
    for(int i=0;i<8;i++)if(i!=fixed_rank){I q=r[i][col];for(int j=col;j<12;j++)r[i][j]=mod(r[i][j]-q*r[fixed_rank][j]);}
    fixed_rank++;
   }
   if(fixed_rank==4){
    std::array<I,5> values{};
    for(int y=0;y<5;y++){
     I q[4][4];for(int i=0;i<4;i++)for(int j=0;j<4;j++)q[i][j]=mod(r[i+4][j+4]+y*r[i+4][j+8]);
     I det=1;
     for(int col=0;col<4;col++){
      int k=col;while(k<4&&!q[k][col])k++;
      if(k==4){det=0;break;}
      if(k!=col){for(int j=0;j<4;j++)std::swap(q[k][j],q[col][j]);det=mod(-det);}
      I pivot=q[col][col];det=det*pivot%prime;I inv=powm(pivot,prime-2);
      for(int i=col+1;i<4;i++){I factor=q[i][col]*inv%prime;for(int j=col;j<4;j++)q[i][j]=mod(q[i][j]-factor*q[col][j]);}
     }values[y]=det;
    }
    std::array<I,5> falling={1,0,0,0,0};I factorial=1;
    for(int degree=0;degree<=4;degree++){
     I scale=values[0]*powm(factorial,prime-2)%prime;
     for(int j=0;j<=degree;j++)poly[j]=mod(poly[j]+scale*falling[j]);
     for(int i=0;i<4-degree;i++)values[i]=mod(values[i+1]-values[i]);
     std::array<I,5> next{};for(int j=0;j<=degree&&j<4;j++){next[j]=mod(next[j]-degree*falling[j]);next[j+1]=mod(next[j+1]+falling[j]);}
     falling=next;factorial=factorial*(degree+1)%prime;
    }
   }else rank_defects++;
   std::vector<int> ys;
   for(int y=-8;y<=8;y++){I value=0;for(int j=4;j>=0;j--)value=mod(value*y+poly[j]);if(!value)ys.push_back(y);}
   if(!ys.empty()){
    roots+=ys.size();std::cout<<"{\"event\":\"MODULAR_PENCIL_ROOTS\",\"high\":"<<id<<",\"fixed_rank\":"<<fixed_rank<<",\"sy\":[";
    for(size_t i=0;i<ys.size();i++){if(i)std::cout<<',';std::cout<<ys[i];}std::cout<<"]}\n";std::cout.flush();
   }
  }
  for(auto v:poly){char raw[2]={char(v&255),char(v>>8)};cert.write(raw,2);}
 }
 double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-t).count();
 std::cerr<<"{\"event\":\"complete\",\"start\":"<<start<<",\"end\":"<<end<<",\"modular_integer_roots\":"<<roots<<",\"fixed_rank_defects\":"<<rank_defects<<",\"theorem_skipped_high_vectors\":"<<theorem<<",\"seconds\":"<<seconds<<"}\n";
}
