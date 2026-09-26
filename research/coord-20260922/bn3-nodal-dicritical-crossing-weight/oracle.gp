\\ PARI/GP oracle for the local model W_n=(z^n+w*z,w): (C.D) for C={w=0}, fold type on D, unibranch preimage.
ok=0;tot=0;
rep(s,c)=tot++;if(c,ok++;print("PASS ",s),print("FAIL ",s));
{for(n=3,8,
  f=z^n+w*z-x; D=polresultant(f,deriv(f,z),z);
  rep(Str("n=",n," ord_x D(x,0)=n-1"), valuation(subst(D,w,0),x)==n-1);
  z0=5/7; g=subst(subst(f,x,(1-n)*z0^n),w,-n*z0^(n-1));
  rep(Str("n=",n," root z0 of multiplicity exactly 2"), valuation(g,z-z0)==2);
  q=g/(z-z0)^2; rep(Str("n=",n," other n-2 roots simple"), poldisc(q)!=0 && subst(q,z,z0)!=0);
  rep(Str("n=",n," z^n-x irreducible over Q(x)"), polisirreducible(z^n-x));
  \\ C tangent line x=0: preimage z*(z^(n-1)+w): two branches
  rep(Str("n=",n," C={x=0}: ord_w D(0,w)=n"), valuation(subst(D,x,0),w)==n));
print("oracle: ",ok,"/",tot);}
