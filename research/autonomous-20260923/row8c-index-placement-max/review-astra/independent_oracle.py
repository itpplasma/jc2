import sympy as S
from math import gcd
import json
from pathlib import Path
t,u,w,s=S.symbols('t u w s')
def jac(p,q,a,b): return S.factor(S.diff(p,a)*S.diff(q,b)-S.diff(p,b)*S.diff(q,a))
x=(1+t*s)/t**2;y=t**3/(1+t*s)
assert jac(x,y,t,s)==-t/(1+t*s)
assert S.simplify((-t/(1+t*s)).subs(s,1+t*w)*t+t**2/(1+t+t**2*w))==0
# Independent implicit target equation determines index and fibre degree.
p=w*w+t**3;q=w**3+w+S.Rational(3,2)*w*t**3
implicit=S.Poly(S.expand(q*q-p*(p+1)**2),t)
assert min(m[0] for m,c in implicit.terms())==3
assert jac(p,q,t,w)==3*t**2*(3*t**3+2)/2
assert S.degree(p.subs(t,0)-5,w)==2
# Tangentially nonconstant P with any Q pole has a negative form order.
for b in range(1,6):
 j=jac(w*w+w,t**(-b)*(w+2),t,w)
 assert S.simplify(j*t**(b+1)-b*(2*w+1)*(w+2))==0
# A multiplicity-two branch need not be two intersection points: cusp oracle.
# Gamma: u^2=t^3, normalization t=z^2,u=z^3, intersection with t=0 is 2.
z=S.symbols('z');assert (u*u-t**3).subs({t:z*z,u:z**3})==0
assert S.degree(u*u,u)==S.degree(z*z,z)==2
# Compute fibre orders from lattice membership, not witness permutations.
def order(v,a,b,c):
 for n in range(1,1000):
  if n*v[1]%c==0 and (n*v[0]-(n*v[1]//c)*b)%a==0:return n
 raise AssertionError
orders=[order((3,2),*L) for L in [(9,3,1),(18,14,1),(9,1,3)]]
assert orders==[3,18,27]
assert [order((2,3),*L) for L in [(9,3,1),(18,14,1),(9,1,3)]]==[9]*3
# Brute-force cap index oracle independent of author's divisor-of-four enumeration.
menus={o:[e for e in range(1,1000) if e//gcd(e,4)==o] for o in [3,9,18,27]}
assert menus=={3:[3,6,12],9:[9,18,36],18:[72],27:[27,54,108]}
result={'status':'PASS','index_from_implicit_equation':3,'pole_mutations':5,'weighted_branch_contact':2,'lattice_fibre_orders':orders,'cap_indices':menus}
Path(__file__).with_name('oracle-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
