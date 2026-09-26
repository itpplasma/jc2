\\ Prop D second engine (PARI/GP), independent random data. Homogenize with w
\\ to read total degree and top form.
setrand(99);
rr() = my(a=random(19)-9); if(a==0,1,a)/(1+random(4));
form(d) = sum(i=0,d, rr()*f^i*u^(d-i));
ple(d) = sum(i=0,d, sum(j=0,d-i, rr()*f^i*u^j));
tdeg(p) = my(h=substvec(p,[f,u],[f*w,u*w])); poldegree(h,w);
ttop(p) = my(h=substvec(p,[f,u],[f*w,u*w]), D=poldegree(h,w)); polcoef(h,D,w);
et = 5/11; npass = 0; ntot = 0;
chk(name, P, Q, gg, pd, pt) = {
  my(GF = gg(P,Q)); ntot++;
  if(subst(GF,f,0)!=0, print(name," f does not divide"); return);
  my(ok = (tdeg(GF)==pd) && (ttop(GF)-pt==0)); npass += ok;
  print(name, " deg=", tdeg(GF), " pred=", pd, if(ok," PASS"," FAIL"));
}
g0(P,Q) = Q^2 - P*(P+et)^2;
{
for(G=2,3,
  S = f*form(G-1); al = rr(); be = rr(); while(al^3==be^2, be++);
  P = al*S^2 + f*ple(2*G-2) + u^2; Q = be*S^3 + f*ple(3*G-2) + u^3 + et*u;
  chk(Str("I G=",G), P, Q, g0, 6*G, (be^2-al^3)*S^6);
  P = S^2 + f*ple(2*G-2) + u^2; Q = S^3 + f*ple(3*G-2) + u^3 + et*u;
  R = P^3 - Q^2; chk(Str("III G=",G," degR=",tdeg(R)), P, Q, g0, tdeg(R), -ttop(R));
  a2 = rr(); a1 = rr(); A = (x->a2*x^2 + a1*x);
  Qo = be*S^3 + f*ple(3*G-2) + A(u^2) + u^3 + et*u; Po = al*S^2 + f*ple(2*G-2) + u^2;
  chk(Str("IV G=",G), Po, Qo, ((P,Q)->(Q-A(P))^2 - P*(P+et)^2), 8*G, a2^2*al^4*S^8));
G = 4; S = f*form(3); p = u^2 + f*ple(2); q2 = u^3 + et*u + f*ple(2);
P = S^2 + p; Q = S^3 + 3/2*S*p + q2; R = P^3 - Q^2;
chk(Str("II G=4 degR=",tdeg(R)), P, Q, g0, 4*G, -2*et*S^4);
print(if(npass==ntot,"ALL PASS ","SOME FAIL "), npass, "/", ntot);
}
