"""Exact degree-eleven classification and singularity oracle, over QQ."""
import sympy as S
import json
from pathlib import Path
t,u,z,a,x=S.symbols('t u z a x');p=t**3+t**2
Q=486*t**10+360*t**9-1701*t**8-2556*t**7-980*t**6
R=10206*t**11+89397*t**8+129492*t**7-100408*t**5-50204*t**4
E=8*a**4-2464*a**3+278075*a**2-13605438*a+243913131
cs=S.symbols('c0:9');h=sum(cs[i]*t**i for i in range(9));q=S.integrate(h*S.diff(p,t),t)
constraints=[]
for v in [S.Integer(0),-S.Rational(2,3)]:
 pp=S.expand(p.subs(t,v+z)-p.subs(t,v));qq=S.expand(q.subs(t,v+z)-q.subs(t,v));B=S.symbols('B1:4')
 rem=S.expand(qq-sum(B[i-1]*pp**i for i in range(1,4)))
 sol=S.solve([rem.coeff(z,i) for i in [2,4,6]],B);rem=S.expand(rem.subs(sol))
 constraints += [rem.coeff(z,i) for i in [3,5]]
M,_=S.linear_eq_to_matrix(constraints,cs);assert M.rank()==4
basis=[1,p,p**2,S.cancel(S.diff(Q,t)/S.diff(p,t)),S.cancel(S.diff(R,t)/S.diff(p,t))]
V=S.Matrix.hstack(*[S.Matrix([S.Poly(b,t).nth(i) for i in range(9)]) for b in basis]);assert V.rank()==5 and M*V==S.zeros(4,5)
# Independent behavioral oracle: collisions from a completely arbitrary q,
# with no derivative-divisibility or local Taylor assumptions imposed.
r=t*t-u*t+u*u+u
def dd(f): return S.factor(S.rem(S.div(S.expand(f-f.subs(t,u-t)),2*t-u,t)[0],r,t))
c=S.symbols('d0:12');arb=sum(c[i]*t**i for i in range(12));D=u**3*(3*u+4)**3
CM,_=S.linear_eq_to_matrix(S.Poly(S.rem(dd(arb),D,u),u).all_coeffs(),c)
assert CM.rank()==6
BV=S.Matrix.hstack(*[S.Matrix([S.Poly(b,t).nth(i) for i in range(12)]) for b in [1,p,p**2,p**3,Q,R]])
assert BV.rank()==6 and CM*BV==S.zeros(6,6)
N=S.cancel(dd(R+a*Q)/D);assert S.denom(N)==1
assert S.expand(S.discriminant(N,u)+2916*(a-97)*(a-57)*E)==0
assert N.subs(u,0)==-6*(a-55) and S.expand(N.subs(u,-S.Rational(4,3))-6*(a-99))==0
NX=S.resultant(N,x+u*(u+1)**2,u)
assert S.expand(S.discriminant(NX,x)+11668386076252416*(a-97)**7*(a-57)**7*E)==0
assert S.factor(NX.subs(x,0))==-6*(a-97)**2*(a-55)
assert S.expand(NX.subs(x,S.Rational(4,27))-6*(a-99)*(a-57)**2)==0
assert S.gcd(E,S.diff(E,a))==1
# Exact algebraic field with any root of the irreducible quartic.
assert S.Poly(E,a).is_irreducible
K=S.QQ.alg_field_from_poly(S.Poly(E,a));alpha=K.ext
NK=S.Poly(N.subs(a,alpha),u,domain=K)
g=S.gcd(NK,NK.diff());assert g.degree()==1
assert S.gcd(g,NK.diff().diff()).degree()==0
assert S.gcd(NK,S.Poly(u*(3*u+4)*(u+1)*(3*u+1),u,domain=K)).degree()==0
# Residual simple collisions have distinct x from the double collision.
NXK=S.Poly(NX.subs(a,alpha),x,domain=K);gx=S.gcd(NXK,NXK.diff());assert gx.degree()==1
for v in [55,99]:
 nv=S.Poly(N.subs(a,v),u);assert S.gcd(nv,nv.diff()).degree()==0
 end=0 if v==55 else -S.Rational(4,3)
 assert nv.eval(end)==0 and nv.diff().eval(end)!=0
# Actual extra preimages at the two excluded non-unibranch endpoint values.
for av,tv,sv in [(97,0,-1),(57,-S.Rational(2,3),S.Rational(1,3))]:
 f=R+av*Q
 assert p.subs(t,tv)==p.subs(t,sv) and f.subs(t,tv)==f.subs(t,sv)
# Positive, negative, mutation controls independently on collision behavior.
assert S.rem(dd(Q),D,u)==0 and S.rem(dd(R),D,u)==0
assert S.rem(dd(t**4),D,u)!=0
assert S.rem(dd(R+t**4),D,u)!=0
out={'result':'PASS','jet_rank':4,'collision_rank':6,'normal_form_R':str(R),'collision_residual':str(S.factor(N)),'exceptional_quartic':str(E),'quartic_stratum':'two A6, one A3 tacnode, two nodes','upgrade_parameters':[55,99],'nonunibranch_endpoint_parameters':[57,97]}
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
