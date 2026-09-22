from sage.all import *
p=101
F=GF(p); R=PolynomialRing(F,'z'); z=R.gen()
for m,b in [(1,1),(1,2),(2,1),(2,3),(3,2)]:
 t=-z*z+m*z+b; s=z-t*t; k=1+s*s*t
 polys=[s*k,3*k-2]
 degrees=[g.degree() for H in polys for g,e in H.factor()]
 ext=int(lcm(degrees))
 print('candidate',m,b,'extension',ext,flush=True)
 if ext>30: continue
 E=GF(p**ext,'a'); RE=PolynomialRing(E,'z'); zz=RE.gen()
 P=s*k*(3*k-2); v=k*k*(k-1); W=t*(3*k+1)/27
 PP=P.derivative(); PPP=PP.derivative(); vv=v.derivative(2); vvv=v.derivative(3); WP=W.derivative()
 total=E(0); counts=[]; valid=True
 for H,v0 in [(s*k,F(0)),(3*k-2,-F(4)/27)]:
  roots=RE(H).roots(multiplicities=False)
  if len(roots)!=H.degree() or any(PP(r)==0 for r in roots): valid=False;break
  if len(set(W(r) for r in roots))!=len(roots): valid=False;break
  data=[]; d=2*v0+F(4)/27
  U=PowerSeriesRing(E,'u',default_prec=4); u=U.gen()
  for r in roots:
   aa=1/PP(r); bb=-PPP(r)/PP(r)**3
   c=vv(r)/(2*PP(r)**2); e=vvv(r)/(6*PP(r)**3)-vv(r)*PPP(r)/(2*PP(r)**4)
   assert c==W(r)/d and e==WP(r)/(d*PP(r))
   gamma=(3*PPP(r)**2-PP(r)*P.derivative(3)(r))/(6*PP(r)**5)
   zzjet=U(r)+aa*u+(bb/2)*u**2+gamma*u**3+O(u**4)
   assert P(zzjet)==u+O(u**4)
   assert v(zzjet)==U(v0)+c*u**2+e*u**3+O(u**4)
   data.append((r,aa,bb,c,e))
  subtotal=E(0)
  for r,aa,bb,c,e in data:
   for q,a2,b2,c2,e2 in data:
    if r==q:continue
    A0=(r-q)*aa*a2
    A1=(aa-a2)*aa*a2+(r-q)*(bb*a2+aa*b2)
    subtotal+=A1/(c-c2)-A0*(e-e2)/(c-c2)**2
  assert subtotal**p==subtotal
  counts.append((len(roots),str(subtotal)))
  total+=subtotal
 if valid:
  print('RESULT',m,b,counts,'total',total,flush=True)
