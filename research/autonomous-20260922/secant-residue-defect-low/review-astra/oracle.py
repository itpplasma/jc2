from sage.all import *
F=GF(101); R=PolynomialRing(F,'z'); z=R.gen()
t=-z*z+z+1; s=z-t*t; k=1+s*s*t
P=s*k*(3*k-2); v=k*k*(k-1); W=t*(3*k+1)/27
E=GF(101**12,'a'); RE=PolynomialRing(E,'z'); L=LaurentSeriesRing(E,'u',default_prec=6); u=L.gen()
sums=[]; count=0
for H,v0 in [(s*k,F(0)),(3*k-2,-F(4)/27)]:
 roots=RE(H).roots(multiplicities=False)
 assert len(roots)==H.degree()
 assert len(set(W(r) for r in roots))==len(roots)
 branches=[]
 for r in roots:
  assert P.derivative()(r)!=0 and P(r)==0 and v(r)==v0
  j=L(r)
  for n in range(1,4):
   error=(P(j)-u)[n]
   j-=error/P.derivative()(r)*u**n
  assert all((P(j)-u)[n]==0 for n in range(4))
  branches.append(j.add_bigoh(4))
 subtotal=E(0)
 for i,a in enumerate(branches):
  for j,b in enumerate(branches):
   if i==j: continue
   den=v(a)-v(b)
   assert den.valuation()==2
   form=(a-b)*a.derivative()*b.derivative()/den
   subtotal+=form[-1]
   assert (u*u*form)[-1]==0
   # Deliberately replacing the weight by the symmetric weight 1
   # produces h^2 in the transformed numerator; paired residues cancel.
   reverse=(b-a)*b.derivative()*a.derivative()/(v(b)-v(a))
   assert form[-1]==reverse[-1]
   mutated=(a-b)*form
   mutated_reverse=(b-a)*reverse
   assert mutated[-1]+mutated_reverse[-1]==0
   count+=1
 sums.append(F(subtotal))
assert count==272 and sums==[F(68),F(51)] and sum(sums)==18
print('PASS direct iterative inverse-series oracle: 272 length-two pairs; subtotals',sums,'total',sum(sums),'true P^2 weight zero pairwise; symmetric-weight mutation cancels')
