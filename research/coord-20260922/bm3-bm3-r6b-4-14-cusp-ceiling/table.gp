gaps(v)={my(S=vector(200),c=0);S[1]=1;for(n=1,199,for(i=1,#v,if(n>=v[i]&&S[n-v[i]+1],S[n+1]=1)));for(n=1,199,if(!S[n+1],c++));c};
N0(j)=if(j==1,23,j==3,21,j==5,17,j==7,15,13);
{L=List();forstep(j=1,27,2,my(a=28-j,B=17-j,fd=(39-j)/2,g=gaps([4,14,a]));if(fd>g,print("j=",j," impossible");next);
 my(em=min((N0(j)+1)\2,floor(fd)));for(e=2,em,my(G=if(B,gcd(e,B),e));if(G>=3,listput(L,[j,e]))));print("SURVIVORS ",Vec(L)," ",#L)};
quit;
