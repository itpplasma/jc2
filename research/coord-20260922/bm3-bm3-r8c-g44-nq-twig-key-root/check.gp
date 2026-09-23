\\ Engine 2 (PARI/GP), independent re-derivation. Variables u,f; alpha=a, beta=b symbolic.
J(A,B)=deriv(A,u)*deriv(B,f)-deriv(A,f)*deriv(B,u);
okall=1; chk(nm,c)=print(if(c,"PASS ","FAIL "),nm); if(!c,okall=0);
\\ C: solve for (i,j) with J(u^22 f^66,u^i f^j) a nonzero multiple of u^33 f^99, by search
sol=[]; for(i=0,40,for(j=0,120, T=J(u^22*f^66,u^i*f^j); if(T!=0 && T/(u^33*f^99)==polcoef(polcoef(T,33,u),99,f), sol=concat(sol,[[i,j,T/(u^33*f^99)]]))));
chk(Str("C unique Jacobian point ",sol), #sol==1 && sol[1][1]==12 && sol[1][2]==34);
\\ D: auxiliary solved from scratch: F=u*f*(c0+c1*t+c2*t^2), J(g^2,g*F)=g^3
t=u*f^4; g=u^3*f*(t-a)^8;
F=u*f*(c0+c1*t+c2*t^2); E=J(g^2,g*F)-g^3;
\\ collect coefficients in u,f -> linear system in c0,c1,c2
L=[]; Eu=E; for(k=0,poldegree(Eu,u), cu=polcoef(Eu,k,u); for(m=0,poldegree(cu,f), cm=polcoef(cu,m,f); if(cm!=0,L=concat(L,[cm]))));
M=matrix(#L,3,r,s,polcoef(L[r],1,[c0,c1,c2][s])); rhs=vector(#L,r,-subst(subst(subst(L[r],c0,0),c1,0),c2,0))~;
S=matsolve(M[1..3,],rhs[1..3]); Fs=subst(subst(subst(F,c0,S[1]),c1,S[2]),c2,S[3]);
chk(Str("D auxiliary solves: J(g^2,gF)=g^3 exactly, h=",factor(Fs/(u*f))), J(g^2,g*Fs)==g^3);
H=g*Fs; pts=[]; for(k=0,poldegree(H,u), cu=polcoef(H,k,u); for(m=0,poldegree(cu,f), if(polcoef(cu,m,f)!=0,pts=concat(pts,[[k,m]]))));
chk(Str("D supp(gF) ",#pts," pts from ",pts[1]," to ",pts[#pts]," on 4i-j=14"), pts[1]==[4,2] && pts[#pts]==[14,42] && #select(p->4*p[1]-p[2]!=14,pts)==0);
h=f*(f^2*u-b); chk("E J(h^22,h^14)=0",J(h^22,h^14)==0);
\\ G: windows. N: J-threshold 154+rho-15=231 -> rho=92; dependent ray (uf^3)^k pole 7k in (92,462)
chk("G N threshold 92, E3 threshold 26", 231-154+15==92 && 66-44+4==26);
Ms=[14,22,33,44,55]; chk(Str("G M ",Ms," give N-poles ",apply(x->7*x,Ms)," E3-poles ",apply(x->2*x,Ms)), vecmin(apply(x->7*x,Ms))>92 && vecmax(apply(x->7*x,Ms))<462 && vecmin(apply(x->2*x,Ms))>26 && vecmax(apply(x->2*x,Ms))<132);
\\ lower-face rho: 22+rho-3>33 forces dependence r g^m (weight 11m), else rho=14
chk("G lower-face Jacobian weight 14, dependent 11m in (14,66)", 33-22+3==14 && select(m->11*m>14&&11*m<66,[1..6])==[2,3,4,5]);
\\ H: L0 domination
bad=0; for(q=1,#Ms, for(D=0,Ms[q]\4, if(19*D>=7*Ms[q]||5*D>=2*Ms[q],bad++))); chk("H L0 monomials dominated", bad==0);
print(if(okall,"ALL PASS","SOME FAIL"));
