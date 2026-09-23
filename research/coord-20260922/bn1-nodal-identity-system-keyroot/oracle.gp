\\ bn1 independent oracle (PARI/GP). Run: timeout 120 gp -q oracle.gp
setrand(7);
PB(A,B)=deriv(A,f)*deriv(B,u)-deriv(A,u)*deriv(B,f);
r()=(random(19)-9)/(1+random(5));
ok=0; tot=0;
rep(n,c)={tot++; if(c,ok++;print("PASS ",n),print("FAIL ",n));}
e=2/5;
g(X,Y)=Y^2-X*(X+e)^2;
gX(X,Y)=-(X+e)^2-2*X*(X+e);
P=u^2+f*sum(i=0,2,sum(j=0,3,r()*f^i*u^j)); Q=u^3+e*u+f*sum(i=0,2,sum(j=0,4,r()*f^i*u^j));
GF=g(P,Q); rep("O1a f | g(F)", subst(GF,f,0)==0); H=GF/f; J=PB(P,Q);
rep("O1b (I1)", H*deriv(P,u)+f*PB(H,P)+2*J*Q==0); rep("O1c (I2)", H*deriv(Q,u)+f*PB(H,Q)-J*gX(P,Q)==0);
R=P^3-Q^2+2*e*P^2+e^2*P; rep("O1d R=-fH, J(P,R)=-2JQ", R+f*H==0 && PB(P,R)+2*J*Q==0);
\\ normal form G(a,u) and H0 on the (a,u) plane, kappa symbolic k
G1=u^2+a; G2=u^3+(e+3*a/2)*u; rep("O2a J_(a,u)G=eta+3a/2", deriv(G1,a)*deriv(G2,u)-deriv(G1,u)*deriv(G2,a)==e+3*a/2);
H0=g(G1,G2)*4*k/(a*(3*a+4*e)); rep("O2b H0=-k(u^2+eta+a(4a+5eta)/(3a+4eta))", H0+k*(u^2+e+a*(4*a+5*e)/(3*a+4*e))==0);
\\ uniqueness oracle: lift T through G by Hensel on -(1/2)T^3+(eta+3P/2)T-Q=0, s=f(a(T)); check J(s,T)=1
N=5; kv=3/4;
tr(z)=sum(i=0,N,polcoef(z,i,f)*f^i);
pp=[u^2]; qq=[u^3+e*u];
for(n=0,N-1, Pt=sum(i=0,n,pp[i+1]*f^i); Qt=sum(i=0,n,qq[i+1]*f^i); Jn=polcoef(PB(Pt,Qt),n,f); rho=((n==0)*kv-Jn)/(n+1); ph=r()+r()*u+r()*u^2; p1=subst(rho,u,0)/e; q1=((3*u^2+e)*p1-rho)/(2*u); pp=concat(pp,p1+2*u*ph); qq=concat(qq,q1+(3*u^2+e)*ph)); 
Pr=sum(i=0,N,pp[i+1]*f^i); Qr=sum(i=0,N,qq[i+1]*f^i); rep("O3a recursion output Keller mod f^N", sum(i=0,N-1,polcoef(PB(Pr,Qr)-kv,i,f)!=0)==0);
T=u; for(i=1,N+2, c=tr(-T^3/2+(e+3*Pr/2)*T-Qr); d=tr(-3*T^2/2+e+3*Pr/2); di=1/e; for(j=1,N+2,di=tr(di*(2-d*di))); T=tr(T-c*di));
rep("O3b lift cubic solved mod f^(N+1)", tr(-T^3/2+(e+3*Pr/2)*T-Qr)==0);
A=tr(Pr-T^2); s=tr((e*A+3*A^2/4)/kv);
rep("O3c sigma=(f(a(T)),T) has J=1 mod f^N and sigma=id mod f", sum(i=0,N-1,polcoef(PB(s,T)-1,i,f)!=0)==0 && subst(s,f,0)==0 && subst(T,f,0)==u);
\\ automorphism control (B const): P=u^2+f,Q=u, g=y^2-x, H=-1, J=1
Pa=u^2+f; Qa=u; Ha=(Qa^2-Pa)/f; rep("O4 automorphism control passes (I1)/(I2) with H=-1", Ha==-1 && Ha*deriv(Pa,u)+f*PB(Ha,Pa)==-2*PB(Pa,Qa)*Qa && Ha*deriv(Qa,u)+f*PB(Ha,Qa)==PB(Pa,Qa)*(-1));
print("SUMMARY ",ok," PASS of ",tot); quit
