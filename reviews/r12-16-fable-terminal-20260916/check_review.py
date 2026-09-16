#!/usr/bin/env python3
"""Exact independent R12-16 controls. No universal JC2 conclusion.

Requires Python 3.10+ and SymPy. Fails hard on the first violated assertion.
Predictions precede this execution in working-packet.md. --mutant deliberately
changes one expected row index; it MUST return nonzero.
"""
from __future__ import annotations
import argparse
import json
import platform
from pathlib import Path
import sympy as s

x,y,z,u,t,a = s.symbols('x y z u t a')
checks: list[dict[str, str]] = []

def equal(name: str, lhs: s.Expr, rhs: s.Expr = s.Integer(0)) -> None:
    residual = s.cancel(s.expand(lhs-rhs))
    if residual != 0:
        raise AssertionError(f'{name}: nonzero exact residual {residual}')
    checks.append({'name':name,'result':'PASS','kind':'exact identity'})

def require(name: str, condition: bool, kind: str='exact finite control') -> None:
    if not condition:
        raise AssertionError(name)
    checks.append({'name':name,'result':'PASS','kind':kind})

def jac(f: s.Expr, g: s.Expr, v: s.Symbol=x, w: s.Symbol=y) -> s.Expr:
    return s.expand(s.diff(f,v)*s.diff(g,w)-s.diff(f,w)*s.diff(g,v))

def pull(f: s.Expr, X: s.Expr, Y: s.Expr) -> s.Expr:
    return s.expand(f.subs({x:X,y:Y}, simultaneous=True))

def valuation(f: s.Expr, parameter: s.Symbol) -> int:
    num,den=s.fraction(s.cancel(f))
    if num == 0:
        raise ValueError('zero has no finite valuation')
    def low(p: s.Expr) -> int:
        return min(mon[0] for mon,coef in s.Poly(p,parameter).terms() if coef != 0)
    return low(num)-low(den)

def source_rows(f: s.Expr,g: s.Expr) -> dict[int,s.Expr]:
    terms = s.Add.make_args(s.expand(jac(f,g,z,u)))
    rows: dict[int,s.Expr]={}
    for term in terms:
        e=term.as_powers_dict().get(u,s.Integer(0))
        require(f'integer Laurent exponent {len(checks)}', bool(e.is_integer))
        coefficient=s.cancel(term/u**e)
        require(f'coefficient independent of u {len(checks)}',not coefficient.has(u))
        rows[int(e)+1]=s.expand(rows.get(int(e)+1,s.Integer(0))+coefficient)
    return {i:c for i,c in rows.items() if c != 0}

def run(mutant: bool=False) -> dict:
    # Frame tested on nontrivial polynomial automorphisms, independently of A,B.
    fixtures=[(x,y,2,3),(x,y+x**2,2,3),(x+y**3,y,3,5),
              (x+y**2,y+(x+y**2)**2,2,5)]
    for j,(P,Q,m,n) in enumerate(fixtures):
        kap=jac(P,Q)
        require(f'frame {j} Keller hypothesis',bool(kap.is_number and kap != 0))
        dp=lambda f: s.expand(-jac(Q,f)/kap)
        dq=lambda f: s.expand(jac(P,f)/kap)
        V=lambda f: s.expand(m*P*dp(f)+n*Q*dq(f))
        for tag,expr,want in [('dpP',dp(P),1),('dpQ',dp(Q),0),
                              ('dqP',dq(P),0),('dqQ',dq(Q),1),
                              ('VP',V(P),m*P),('VQ',V(Q),n*Q)]:
            equal(f'frame {j} {tag}',expr,s.sympify(want))
        for f in (x,y):
            equal(f'frame {j} commute {f}',dp(dq(f))-dq(dp(f)))
            equal(f'frame {j} Lie dp {f}',V(dp(f))-dp(V(f))+m*dp(f))
            equal(f'frame {j} Lie dq {f}',V(dq(f))-dq(V(f))+n*dq(f))
        equal(f'frame {j} divergence',s.diff(V(x),x)+s.diff(V(y),y),s.Integer(m+n))
        mat=s.Matrix([[s.diff(V(v),w) for w in (x,y)] for v in (x,y)])
        for k,pt in enumerate(s.solve([P,Q],(x,y),dict=True)):
            T=s.Symbol('T')
            equal(f'frame {j} zero {k} spectrum',mat.subs(pt).charpoly(T).as_expr(),(T-m)*(T-n))
    V=lambda f:s.expand(2*x*s.diff(f,x)+3*y*s.diff(f,y))
    equal('negative c sign counterexample (V-2)x=0',V(x)-2*x)
    equal('rational negative eigenfunction',V(1/x),-2/x)
    require('polynomial weights in bounded monomial control nonnegative',
            all(2*i+3*j >= 0 for i in range(9) for j in range(9)))
    # Counterexample to generic action's finite-dimensional weight spaces.
    for k in range(8):
        equal(f'Cstar infinite weight-zero family {k}',
              x*s.diff((x*y)**k,x)-y*s.diff((x*y)**k,y))
    # Canonical order criterion fails for the identity, in a birational chart.
    X,Y=1/u,z*u**3
    equal('canonical positive counterexample chart volume',jac(X,Y,z,u),u)
    equal('canonical chart inverse u',pull(1/x,X,Y),u)
    equal('canonical chart inverse z',pull(y*x**3,X,Y),z)
    require('identity has canonical order +1',valuation(jac(X,Y,z,u),u)==1)
    require('identity divisor not escape',valuation(X,u)==-1 and valuation(Y,u)==3)
    # Universal DZ inference fails in a legitimate birational dicritical chart.
    X,Y=z/u**2,z/u**3
    equal('dicritical chart inverse u',s.cancel(X/Y),u)
    equal('dicritical chart inverse z',s.cancel(X**3/Y**2),z)
    equal('dicritical ratio',s.cancel(Y**2/X**3),1/z)
    equal('dicritical chart volume',jac(X,Y,z,u),-z/u**6)
    h=k=z
    W=3*s.diff(h,z)*k-2*h*s.diff(k,z)
    equal('dicritical nonconstant angular bracket',W,z)
    require('dicritical common angular factor',s.gcd(h,k)==z)
    require('dicritical numerical displacement zero',valuation(jac(X,Y,z,u),u)+5+1==0)
    # Exact sourced row identity survives; shortcut without index fails.
    X,Y=z/u,u**3
    rows=source_rows(pull(x,X,Y),pull(y**2,X,Y))
    require('non-Keller one constant row counterexample',rows=={5:s.Integer(6)})
    expected_keller_index=5 if mutant else 2
    require('source index must be prescribed',set(rows)!={expected_keller_index})
    for R,H,Ac in [(1,3,0),(2,7,t**5+t**4),(3,1,t**6+1)]:
        X=s.sympify(Ac).subs(t,1/u)+z*u**(-R); Y=u**H
        for P,Q in [(x,y),(x,y+x**2),(x+y**3,y)]:
            require(f'full rows Keller R={R} H={H} P={P} Q={Q}',
                    source_rows(pull(P,X,Y),pull(Q,X,Y))=={H-R:s.Integer(H)})
    # All-depth derivative proof has a correct first nonzero term, not all terms.
    rr=z+u**4/4
    P=rr**2+u**2/2; Q=-rr
    equal('higher-coefficient counterexample exact J',jac(P,Q,z,u),u)
    branch=s.sqrt(1-u**2/2)-u**4/4
    equal('higher-coefficient counterexample P=1',P.subs(z,branch),s.Integer(1))
    Qseries=s.series(Q.subs(z,branch),u,0,6).removeO().expand()
    equal('correct first ramification term',Qseries.coeff(u,2),s.Rational(1,4))
    equal('unpredicted higher term',Qseries.coeff(u,4),s.Rational(1,32))
    require('higher row W4 vanishes',source_rows(P,Q)=={2:s.Integer(1)})
    equal('exact derivative along fibre',s.diff(Q.subs(z,branch),u),
          (jac(P,Q,z,u)/s.diff(P,z)).subs(z,branch))
    # Finite cover changes apparent depth: v=u^r.
    v=s.Symbol('v')
    for e in range(1,5):
        for ram in range(1,5):
            J0=jac(z,v**e,z,v)
            J1=jac(z,u**(ram*e),z,u)
            require(f'cover normalization e={e} r={ram}',
                    valuation(J1,u)==ram*valuation(J0,v)+ram-1)
    require('ramified cover produces false intrinsic-depth inference',
            source_rows(z,u**2)=={2:s.Integer(2)} and jac(z,v,z,v)==1)
    # Newton identity's actual failure: larger-weight terms contribute lower rows.
    F=x*(x*y-1)**2; f=s.expand(F+y*F**3)
    X=t**2+z*t; Y=t**(-2)
    Fp=pull(F,X,Y); fp=pull(f,X,Y)
    equal('Newton base F is regular',Fp,z**2+z**3/t)
    require('Newton f regular at t infinity',valuation(fp.subs(t,1/u),u)==0)
    require('Newton y-free row is x',f.subs(y,0)==x)
    fj=s.Poly(f,y)
    require('Newton no advertised leading partners',all(
        s.degree(fj.coeff_monomial(y**j),x)!=j+1 for j in range(1,fj.degree()+1)))
    got=s.expand(fp).coeff(t,2)
    equal('Newton actual t^2 coefficient zero',got)
    require('Newton false prediction would be 1',got != 1)
    # Exact angular polynomial identity, with nonzero-source degeneration.
    h=z**2+a; k=z**3+s.Rational(3,2)*a*z
    W=s.expand(3*s.diff(h,z)*k-2*h*s.diff(k,z)); C=s.expand(k**2-h**3)
    equal('DZ constant W family',W,-3*a**2)
    equal('DZ exact identity',-k*W,s.diff(C,z)*h-3*C*s.diff(h,z))
    require('DZ residual exact degree',s.degree(C,z)==2)
    require('DZ degeneration is excluded',W.subs(a,0)==0 and C.subs(a,0)==0)
    for av in (s.Rational(1),s.Rational(-2),s.Rational(3,7)):
        hh,kk,CC=(s.Poly(e.subs(a,av),z) for e in (h,k,C))
        require(f'DZ coprime/squarefree a={av}',
                all(s.gcd(p,p.diff()).degree()==0 for p in (hh,kk,CC)) and
                all(s.gcd(p,q).degree()==0 for p,q in ((hh,kk),(hh,CC),(kk,CC))))
    # Exact higher-point inclusion-exclusion, not proof of arbitrary Keller data.
    mu,la,lb,delta_b,chi_a,chi_b=s.symbols('mu la lb delta_b chi_a chi_b')
    stratified=la*(chi_a-1)+lb*(chi_b-1)+delta_b
    repaired=la*chi_a+lb*chi_b+(delta_b-la-lb)
    equal('Euler correct crossing formula',stratified,repaired)
    require('two axes Euler double-count control',1+1-1==1 and 1+1!=1)
    # Hyperbola meets line at infinity only, at one of its two infinite places.
    p,q,w=s.symbols('p q w')
    Fh=p*q-w**2
    equal('hyperbola restriction to p=0',Fh.subs(p,0),-w**2)
    require('hyperbola has two distinct infinity points',
            Fh.subs({p:1,q:0,w:0})==0 and Fh.subs({p:0,q:1,w:0})==0)
    equal('hyperbola affine line missed',(p*q-1).subs(p,0),-1)
    # B16 coefficient count audit: first two rows automatically vanish at marks.
    c0,c1,c2,u2,u3,u4=s.symbols('c0 c1 c2 u2 u3 u4')
    U=1-3*y+u2*y**2+u3*y**3+u4*y**4; Cpoly=c0+c1*y+c2*y**2
    ell=y**3*Cpoly**2/2-2*U+1
    residual=s.expand(3*(ell**2-1-4*y)-8*U*(U-1+y*s.diff(U,y)))
    equal('B16 constant coefficient already zero',residual.coeff(y,0))
    equal('B16 linear coefficient already zero',residual.coeff(y,1))
    return {'schema':1,'review':'r12-16-fable-terminal','source_sha':
            '4e547206fa4cb54efb3dbe521851959da1bd8575',
            'python':platform.python_version(),'sympy':s.__version__,
            'arithmetic':'exact symbolic rational arithmetic; no floating point',
            'scope':'finite identity and negative-control checks, not universal proof or repository gate',
            'passed':len(checks),'failed':0,'checks':checks}

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json',type=Path,help='write exact check results')
    parser.add_argument('--mutant',action='store_true',help='deliberate failing control')
    args=parser.parse_args()
    result=run(args.mutant)
    if args.json:
        args.json.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(f"PASS: {result['passed']} exact assertions. No universal JC2 proof claim.")

if __name__=='__main__':
    main()
