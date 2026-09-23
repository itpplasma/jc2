"""Independent involution-jet and free-word behavioral checks; no candidate imports."""
import sympy as S, json
from pathlib import Path
z,t,s,a,u=S.symbols('z t s a u')
p=t**3+t**2
Q=486*t**10+360*t**9-1701*t**8-2556*t**7-980*t**6
R=10206*t**11+89397*t**8+129492*t**7-100408*t**5-50204*t**4
E=8*a**4-2464*a**3+278075*a**2-13605438*a+243913131
# Other root of p(s)=p(t), chosen to approach the same critical parameter.
rows=[]; jets={}
for c,sgn in [(S.Integer(0),1),(-S.Rational(2,3),-1)]:
 invol=S.series((-(c+z)-1+sgn*S.sqrt(1-2*(c+z)-3*(c+z)**2))/2,z,0,10).removeO()
 # Efficient truncated multiplication over QQ.
 def trunc(f): return sum(co*z**e[0] for e,co in S.Poly(f,z).terms() if e[0]<10)
 powers=[S.Integer(1)]
 for k in range(11): powers.append(trunc(S.expand(powers[-1]*invol)))
 diffs=[S.expand((c+z)**k-powers[k]) for k in range(12)]
 for j in range(1,7): rows.append([d.coeff(z,j) for d in diffs])
 def jet(f):
  f=S.Poly(f,t); return S.expand(sum(f.nth(k)*diffs[k] for k in range(12)))
 jr,jq=jet(R),jet(Q)
 jets[str(c)]={'order7':str(S.factor(jr.coeff(z,7)+a*jq.coeff(z,7)))}
 av=55 if c==0 else 99
 assert jr.coeff(z,7)+av*jq.coeff(z,7)==0
 assert jr.coeff(z,9)+av*jq.coeff(z,9)!=0
 jets[str(c)]['upgrade_order9']=str(jr.coeff(z,9)+av*jq.coeff(z,9))
M=S.Matrix(rows); assert M.rank()==6
B=S.Matrix.hstack(*[S.Matrix([S.Poly(f,t).nth(k) for k in range(12)]) for f in [1,p,p**2,p**3,Q,R]])
assert B.rank()==6 and M*B==S.zeros(12,6)
mutation=S.Matrix([1 if k==4 else 0 for k in range(12)])
assert M*mutation!=S.zeros(12,1)
assert M*(B[:,5]+mutation)!=S.zeros(12,1)
# Raw ordered-pair collision equations, before symmetric reparametrization.
pp=S.div(p-p.subs(t,s),t-s,t)[0]
qq=S.div((R+a*Q)-(R+a*Q).subs(t,s),t-s,t)[0]
raw=S.rem(qq,pp,t)
# Substitute t=u-s and use the p-collision quadratic for s.
reduced=S.factor(S.rem(S.expand(raw.subs(t,u-s)),s*s-u*s+u*u+u,s))
N=S.cancel(reduced/(u**3*(3*u+4)**3))
assert S.denom(N)==1 and S.degree(N,u)==4
# A contact is a critical value of the rational map assigning a to a collision.
A=S.solve(N,a)[0]
critical=S.fraction(S.cancel(S.diff(A,u)))[0]
elim=S.factor(S.resultant(critical,S.together(a-A).as_numer_denom()[0],u))
assert S.rem(elim,E,a)==0
assert S.expand(S.discriminant(N,u)+2916*(a-97)*(a-57)*E)==0
assert S.Poly(E,a).is_irreducible
K=S.QQ.alg_field_from_poly(S.Poly(E,a)); NK=S.Poly(N.subs(a,K.ext),u,domain=K)
g=S.gcd(NK,NK.diff()); assert g.degree()==1 and S.gcd(g,NK.diff().diff()).degree()==0
assert S.gcd(NK,S.Poly(u*(3*u+4)*(u+1)*(3*u+1),u,domain=K)).degree()==0
x=S.symbols('x')
NX=S.resultant(N,x+u*(u+1)**2,u)
assert S.expand(S.discriminant(NX,x)+11668386076252416*(a-97)**7*(a-57)**7*E)==0
assert S.expand(NX.subs(x,0)+6*(a-97)**2*(a-55))==0
assert S.expand(NX.subs(x,S.Rational(4,27))-6*(a-99)*(a-57)**2)==0
NXK=S.Poly(NX.subs(a,K.ext),x,domain=K)
assert S.gcd(NXK,NXK.diff()).degree()==1
for av in [55,99]:
 nn=S.Poly(N.subs(a,av),u)
 assert S.gcd(nn,nn.diff()).degree()==0
 assert S.gcd(S.Poly(NX.subs(a,av),x),S.Poly(NX.subs(a,av),x).diff()).degree()==0
for av,tc,sc in [(97,0,-1),(57,-S.Rational(2,3),S.Rational(1,3))]:
 f=R+av*Q
 assert p.subs(t,tc)==p.subs(t,sc) and f.subs(t,tc)==f.subs(t,sc)
# Free-group automorphism check, with a third generator retained.
def red(w):
 out=[]
 for v in w:
  if out and out[-1]==-v: out.pop()
  else: out.append(v)
 return tuple(out)
def inv(w): return tuple(-v for v in w[::-1])
def act(phi,w):
 out=()
 for v in w: out=red(out+(phi[v-1] if v>0 else inv(phi[-v-1])))
 return out
def comp(f,g): return tuple(act(f,w) for w in g)
id=((1,),(2,),(3,)); sig=((2,),(-2,1,2),(3,))
sig2=comp(sig,sig); sig4=comp(sig2,sig2); product=(1,2)
for i in (0,1):
 assert sig2[i]==red(inv(product)+id[i]+product)
 assert sig4[i]==red(inv(product+product)+id[i]+product+product)
assert sig2[2]==sig4[2]==(3,)
# A nontrivial connector involving the third strand, with exact inverse.
b2=((1,),(3,),(-3,2,3)); ib2=((1,),(2,3,-2),(2,))
isig=((1,2,-1),(1,),(3,))
gamma=comp(b2,comp(isig,b2)); igamma=comp(ib2,comp(sig,ib2))
assert comp(gamma,igamma)==id
near=comp(gamma,comp(sig2,igamma)); special=comp(gamma,comp(sig4,igamma))
assert comp(near,near)==special
# Pullback of the transported relation is exactly the original commutator.
comm=(1,2,-1,-2)
assert act(igamma,act(gamma,comm))==comm
out={'verdict':'PASS','unrestricted_q_jet_rank':6,'critical_involution_jets':jets,'collision_residual':str(N),'rational_collision_critical_values':str(elim),'word_checks':'Artin squares, fourth powers, third-strand fixation and nontrivial connector conjugacy exact'}
Path(__file__).with_name('oracle-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
