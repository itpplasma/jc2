\\ reviewer check of the j=15 example on a PARI path (series reversion, gcd at random points)
default(seriesprecision, 30);
pp=x^4+x; qq=x^10+5/2*x^7+15/8*x^4+5/16*x;
f=1+5/2*s^3+15/8*s^6+5/16*s^9+O(s^25);
U=s*f^(-1/10);
S=serreverse(U);
Pu=(S^-4+S^-1)*s^4;
for(i=0,17, if(polcoef(Pu,i)!=0 || i%2, print("a",i,"=",polcoef(Pu,i))));
setrand(7);
for(k=1,3, z=random(1000)/(1+random(97)); g=gcd(pp-subst(pp,x,z),qq-subst(qq,x,z)); print("gcd deg at z=",z,": ",poldegree(g)));
r=qq^2; it=0; while(poldegree(r)>=8 && poldegree(r)%4==0 && it<10, d=poldegree(r)/4; r=r-pollead(r)*pp^d; it++);
print("q^2 - poly(p) remainder: ", r, "  degree ", poldegree(r));
\q
