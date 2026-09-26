#!/usr/bin/env python3
"""Exact finite corroborations of the supplied uniform arguments.

No numerical source is called a Keller counterexample. A PASS verifies these
identities and controls, not an unbounded theorem or an independent review.
"""
from __future__ import annotations
from functools import reduce
from math import gcd
import json
import sympy as S

x,y,u,c,v,W,t,a,b = S.symbols('x y u c v W t a b')
checks: dict[str, bool] = {}

def check(name: str, value: object) -> None:
    good = bool(value)
    checks[name] = good
    if not good:
        raise AssertionError(name)

def bracket(f, g):
    return S.expand(S.diff(f,x)*S.diff(g,y)-S.diff(f,y)*S.diff(g,x))

def weight(f, r, s):
    p=S.Poly(S.expand(f),x,y)
    if p.is_zero: return None
    return max(r*i+s*j for (i,j),coef in p.terms() if coef)

def initial(f, r, s):
    d=weight(f,r,s)
    return S.expand(sum(coef*x**i*y**j for (i,j),coef in S.Poly(f,x,y).terms() if r*i+s*j==d))

# Algebraic outer-face propagation: a connecting edge has one coefficient ratio.
H=x**2*y**2+y
P0=H**2
Q0=3*H**3
check('edge-full-power-identity', S.expand(Q0**2-9*P0**3)==0)
for r,s in [(-1,2),(0,1),(1,1),(2,-1)]:
    ph,qh=initial(P0,r,s),initial(Q0,r,s)
    check(f'edge-initial-identity-{r}-{s}',S.expand(qh**2-9*ph**3)==0)
# Distinct end constants can pass separate end tests but not the connecting edge.
Hp=x*(x*y**2-1); Hm=y
P=Hp**2+Hm**2; Q=Hp**3+2*Hm**3
check('different-end-plus-commutes',bracket(initial(P,2,-1),initial(Q,2,-1))==0)
check('different-end-minus-commutes',bracket(initial(P,-2,1),initial(Q,-2,1))==0)
check('different-end-connecting-edge-fails',bracket(initial(P,-1,2),initial(Q,-1,2))!=0)
check('different-end-not-keller',len(S.Poly(bracket(P,Q),x,y).terms())>1)
check('different-end-top-scalar',S.expand(initial(Q,2,-1)**2-initial(P,2,-1)**3)==0)
check('different-end-bottom-scalar',S.expand(initial(Q,-2,1)**2-4*initial(P,-2,1)**3)==0)
# Same scalar cancellation shrinks both ends. This is a non-Keller algebra control.
Q=Hp**3+Hm**3; T=S.expand(Q**2-P**3)
check('same-scalar-shrinks-top',weight(T,2,-1)<3*weight(P,2,-1))
check('same-scalar-shrinks-bottom',weight(T,-2,1)<3*weight(P,-2,1))
# Universal chain-rule identities, independent of the Keller specialization.
for h,k in [(2,3),(2,5),(3,4)]:
    P=x+x*y+y**2; Q=y+x**2+x*y**2
    T=S.expand(Q**h-a*P**k); J=bracket(P,Q)
    check(f'cancel-bracket-P-{h}-{k}',S.expand(bracket(P,T)-h*J*Q**(h-1))==0)
    check(f'cancel-bracket-Q-{h}-{k}',S.expand(bracket(Q,T)-a*k*J*P**(k-1))==0)
# Galois decomposition/inertia by integer root-of-unity exponents, not floats.
for q in range(1,10):
  for e in range(1,8):
    supports=[[],[q],[1],[q,1],[q+1,2]]
    for jset in supports:
      jset=sorted(set(jset))
      g=reduce(gcd,[q]+[e-j for j in jset]); s=gcd(g,e)
      D=[z for z in range(q) if all((z*(e-j))%q==0 for j in jset)]
      I=[z for z in D if (z*e)%q==0]
      name=f'q{q}-e{e}-j'+','.join(map(str,jset))
      check('decomposition-'+name,len(D)==g)
      check('inertia-'+name,len(I)==s)
      check('primitive-gcd-'+name,s==reduce(gcd,[q,e]+jset))
      check('reduced-primitive-'+name,reduce(gcd,[q//s,e//s]+[j//s for j in jset])==1)
      residue_exponents={(z*e)%q for z in D}
      check('residue-image-'+name,len(residue_exponents)==g//s)
# Explicit primitive quotient and Jacobian chain rule in nonprimitive charts.
for q,e,jset in [(4,2,[2]),(6,4,[2,4]),(6,6,[3]),(8,4,[4,8])]:
    s=reduce(gcd,[q,e]+jset)
    xx=u**(-q)
    yy=u**(q+e)*c-sum((j+1)*u**(q+e-j) for j in jset)
    J=S.det(S.Matrix([[S.diff(xx,u),S.diff(xx,c)],[S.diff(yy,u),S.diff(yy,c)]]))
    check(f'chart-jac-q{q}-e{e}',S.simplify(J+q*u**(e-1))==0)
    xxv=v**(-q//s)
    yyv=v**((q+e)//s)*c-sum((j+1)*v**((q+e-j)//s) for j in jset)
    check(f'primitive-substitution-q{q}-e{e}',S.expand(yyv.subs(v,u**s)-yy)==0)
    Jv=S.det(S.Matrix([[S.diff(xxv,v),S.diff(xxv,c)],[S.diff(yyv,v),S.diff(yyv,c)]]))
    check(f'primitive-chain-q{q}-e{e}',S.simplify(s*u**(s-1)*Jv.subs(v,u**s)-J)==0)
# Actual mixed-prefix self-conductor and exact cross-contact via elimination.
def order(poly):
    terms=S.Poly(S.expand(poly),u).terms()
    return min(exp[0] for exp,coef in terms if coef)

for q,e,exps in [(2,3,[6]),(3,2,[6]),(2,2,[5]),(3,2,[5,7]),(4,3,[6,10])]:
    r=2*q+e; gg=q; K=0
    chi=sum((i+1)*u**m for i,m in enumerate(exps))
    for m in sorted(exps):
        nxt=gcd(gg,m); K+=(gg-nxt)*m; gg=nxt
    check(f'primitive-resultant-q{q}-e{e}-{exps}',gcd(gg,r)==1)
    Fa=S.resultant(u**q-v,W-chi-a*u**r,u)
    wa=chi+a*u**r
    cs=order(S.diff(Fa,W).subs({v:u**q,W:wa},simultaneous=True))-(q-1)
    contact=order(Fa.subs({v:u**q,W:chi+b*u**r},simultaneous=True))
    check(f'self-conductor-q{q}-e{e}-{exps}',cs==K+(gg-1)*r-q+1)
    check(f'cross-contact-q{q}-e{e}-{exps}',contact==K+gg*r)
    coeff=S.Poly(S.expand(Fa.subs({v:u**q,W:chi+b*u**r},simultaneous=True)),u).coeff_monomial(u**contact)
    check(f'contact-coeff-residue-q{q}-e{e}-{exps}',S.simplify(coeff/(b**gg-a**gg)).free_symbols <= set())
# Exceptional lifts c and -c are the same branch in g=2, not excess contact.
F=S.resultant(u**2-v,W+u**6-a*u**7,u)
check('deck-lifts-same-branch',S.expand(F.subs(a,-a)-F)==0)
check('different-residue-distinct-branches',S.expand(F.subs(a,2)-F.subs(a,1))!=0)
report={'status':'PASS','checks_passed':len(checks),
        'python_tests':'finite identities/controls only', 'sympy':S.__version__,
        'universal_proof_certified':False,'independent_review':False,
        'checks':list(checks)}
print(json.dumps({k:v for k,v in report.items() if k!='checks'},indent=2))
from pathlib import Path
Path(__file__).with_name('check_followthrough_results.json').write_text(json.dumps(report,indent=2)+'\n')
