#!/usr/bin/env python3
"""Exact replay for R16-X3; no conjecture solver or finite-cap promotion.

Python 3.10+, SymPy. Run: python verify_x3.py --output-dir results
The tests supplement the all-degree arguments in notes 01/02.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from itertools import combinations
from pathlib import Path
import sympy as s

w, q, r, x, y = s.symbols('w q r x y')
T = w*(w-1)
Z = 2*w-1
RAT = s.Rational
checks: list[str] = []


def check_zero(expr: s.Expr, label: str) -> None:
    value = s.cancel(s.expand(expr))
    if value != 0:
        raise AssertionError(f'{label}: {value}')
    checks.append(label)


def weight_bracket(f: dict[int, s.Expr], g: dict[int, s.Expr]) -> dict[int, s.Expr]:
    """Entire bracket, not an extremal or linear-wedge relaxation."""
    out: dict[int, s.Expr] = {}
    for i, a in f.items():
        for j, b in g.items():
            k = i+j+1
            out[k] = out.get(k, s.S.Zero) + i*a*s.diff(b,w)-j*s.diff(a,w)*b
    return {k: s.expand(v) for k,v in sorted(out.items())}


def normal(expr: s.Expr) -> s.Expr:
    return s.rem(s.Poly(s.expand(expr),w),s.Poly(w*w-w-q*q*r,w)).as_expr().expand()


def ambient_bracket(f: s.Expr, g: s.Expr) -> s.Expr:
    return normal((2*w-1)*(s.diff(f,q)*s.diff(g,r)-s.diff(f,r)*s.diff(g,q))
          +q*q*(s.diff(f,q)*s.diff(g,w)-s.diff(f,w)*s.diff(g,q))
          +2*q*r*(s.diff(f,w)*s.diff(g,r)-s.diff(f,r)*s.diff(g,w)))


def jac(f: s.Expr, g: s.Expr) -> s.Expr:
    return s.expand(s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x))


def decoder_checks() -> None:
    D=1+x*x*y
    qq=x*D; ww=D*D; rr=2*y+x*x*y*y
    check_zero(qq*qq*rr-ww*(ww-1),'native relation')
    check_zero(jac(qq,ww)-2*qq*qq,'native J(q,w)')
    check_zero(jac(qq,rr)-2*(2*ww-1),'native J(q,r)')
    check_zero(jac(ww,rr)-4*qq*rr,'native J(w,r)')
    for point in ({x:1,y:0},{x:-1,y:-2}):
        for a,b in zip((qq,ww,rr),(1,1,0)):
            check_zero(a.subs(point)-b,'native fixed collision')
    check_zero(jac(qq,1-ww)+2*qq*qq,'reflected decoder sign')
    # Exact algebra underlying the analytic escaping family.
    t,D0,rho=s.symbols('t D0 rho')
    sub={x:t,y:(D0-1)/t**2}
    check_zero(qq.subs(sub,simultaneous=True)-t*D0,'escape q')
    check_zero(ww.subs(sub,simultaneous=True)-D0**2,'escape w')
    check_zero(rr.subs(sub,simultaneous=True)-(D0**2-1)/t**2,'escape r')
    # Compare three literal definitions on nontrivial regular elements.
    basis=[q,w,r,q*w,q*r,w*r,q*q,r*r,w*r*r,q*q*w]
    rr0=T/q**2
    for i,j in combinations(range(len(basis)),2):
        f,g=basis[i],basis[j]
        fl=f.subs(r,rr0);gl=g.subs(r,rr0)
        chart=q*q*(s.diff(fl,q)*s.diff(gl,w)-s.diff(fl,w)*s.diff(gl,q))
        native=ambient_bracket(f,g)
        check_zero(native.subs(r,rr0)-chart,f'chart/ambient bracket {i},{j}')
        ff=f.subs({q:qq,w:ww,r:rr},simultaneous=True)
        gg=g.subs({q:qq,w:ww,r:rr},simultaneous=True)
        check_zero(jac(ff,gg)-2*native.subs({q:qq,w:ww,r:rr},simultaneous=True),
                   f'native/ambient bracket {i},{j}')
    # A sum of brackets is intentionally NOT reported as a pair.
    check_zero(ambient_bracket(q,r*(2*w-1))-6*ambient_bracket(w,r*q)-1,
               'linear sum-of-brackets control only')
    # Decomposability is an identity for actual coefficient pairs.
    aa=s.symbols('a0:5');bb=s.symbols('b0:5')
    p=lambda i,j:aa[i]*bb[j]-aa[j]*bb[i]
    for i,j,k,l in combinations(range(5),4):
        check_zero(p(i,j)*p(k,l)-p(i,k)*p(j,l)+p(i,l)*p(j,k),
                   f'actual-pair Pluecker {i},{j},{k},{l}')


def source_coefficient_checks() -> None:
    """No support bound: these are all terms that can enter source weight zero."""
    hh,aa,bb,cc,dd,JJ=[s.Function(name)(w) for name in ['h','a','b','c','d','J']]
    eta,alpha,beta,gamma=s.symbols('eta alpha beta gamma')
    U=aa*q/hh**2+bb*q**2/hh**2+cc*q**3/hh**2+dd*q**4/hh**2
    def trunc(expr:s.Expr,lo:int,hi:int)->dict[int,s.Expr]:
        expr=s.expand(expr)
        return {i:expr.coeff(q,i) for i in range(lo,hi+1)}
    power=trunc(hh**3/q**3*sum(s.binomial(RAT(3,2),j)*U**j for j in range(5)),-3,1)
    root=trunc(hh/q*(1+U/2-U**2/8),-1,1)
    f={-2:hh**2,-1:aa,0:bb,1:cc,2:dd}
    g={i:eta*power.get(i,0)+alpha*f.get(i,0)+beta*root.get(i,0)
         +(gamma if i==0 else 0)+(JJ/hh if i==1 else 0)
       for i in range(-3,2)}
    rows=weight_bracket(f,g)
    for k in range(-4,0):
        check_zero(rows.get(k,0),f'(-2,-3) full row {k}')
    check_zero(rows[0]+2*hh*s.diff(JJ,w),'(-2,-3) exact first source -2hJprime')
    # Trace/Kummer identity for a rational v, before eliminating J.
    d=s.symbols('d',nonzero=True)
    v=s.Function('v')(w)
    yy=s.Function('Y')(w)
    check_zero((s.diff(v/yy,w)-1/yy).subs(s.diff(yy,w),yy*s.diff(hh,w)/(d*hh))
               -(d*hh*s.diff(v,w)-s.diff(hh,w)*v-d*hh)/(d*hh*yy),
               'Kummer derivative identity')
    # General coefficient -kappa/(a Y) H^(1-a), symbolic a.
    a=s.symbols('a',integer=True,positive=True)
    H,Y,kappa=s.symbols('H Y kappa',nonzero=True)
    check_zero(kappa/(-a*Y**a*(Y/H)**(1-a))
               +kappa/(a*Y)*H**(1-a),'formal leading coefficient')


def root_checks() -> None:
    d,m=s.symbols('d m',nonzero=True)
    # Use logarithmic h'/h=m/w+(2d-m)/(w-1) to avoid branch assumptions.
    v=d*T/(m-d)
    check_zero(d*s.diff(v,w)-(m/w+(2*d-m)/(w-1))*v-d,
               'all-parameter minimal angular identity')
    for d0 in range(2,9):
        low=(d0+1)//2
        for m0 in range(low,2*d0-low+1):
            if m0==d0:continue
            hh=w**m0*(w-1)**(2*d0-m0)
            vv=RAT(d0,m0-d0)*T
            check_zero(d0*hh*s.diff(vv,w)-s.diff(hh,w)*vv-d0*hh,
                       f'minimal angular calibration d={d0},m={m0}')
    hh=T*Z**4;vv=2*T*Z
    check_zero(2*hh*s.diff(vv,w)-s.diff(hh,w)*vv-2*hh,'degree-six Kummer control')
    for pt,sl in [(0,2),(1,2),(RAT(1,2),-1)]:
        check_zero(s.diff(vv,w).subs(w,pt)-sl,f'degree-six marked slope {pt}')
    A,al=s.symbols('A al');vc=A*T*(w-al)
    check_zero(s.diff(vc,w).subs(w,0)-A*al,'cubic endpoint slope zero')
    check_zero(s.diff(vc,w).subs(w,1)-A*(1-al),'cubic endpoint slope one')
    solution=s.solve([A*al-2,A*(1-al)-2],[A,al],dict=True)
    if solution != [{A:4,al:RAT(1,2)}]:raise AssertionError(solution)
    checks.append('unique degree-six common root')


def exact_first_root_system(output_dir:Path)->None:
    """Unbounded coefficient-function system after forced extreme rows."""
    t,u,kappa=s.symbols('t u kappa',nonzero=True)
    L=s.symbols('L')
    R,A,C,p,b,c,e,f=[s.Function(n)(w) for n in ['R','A','C','p','b','c','e','f']]
    hh=T*Z**4
    D1=T*p;D2=T*b;D3=hh*T*c
    E3=RAT(3,2)*u/t*hh*D1+RAT(3,4)*u/t**2*T**2*c*b-RAT(1,16)*u/t**3*T**3*c**3+L/t*D3
    E4=RAT(3,2)*u/t*hh*D2+RAT(3,8)*u/t**2*hh*T**2*c**2+L*hh**2
    E5=RAT(3,2)*u/t*hh*D3
    F={2:R**2,1:2*R*A,0:A**2+C,-1:D1,-2:D2,-3:D3,-4:t*hh**2}
    G={3:R**3,2:3*R**2*A,1:R*(3*A**2+RAT(3,2)*C),
       0:A**3+RAT(3,2)*C*A+RAT(3,2)*R*D1,-1:T*e,-2:T*f,
       -3:E3,-4:E4,-5:E5,-6:u*hh**3}
    # Check that the committed compact system is the same literal system.
    spec_path=Path(__file__).parent/'first-root-system.json'
    if not spec_path.exists():
        raise FileNotFoundError(f'Missing committed system: {spec_path}')
    spec=json.loads(spec_path.read_text())
    env={str(fun.func):fun for fun in [R,A,C,p,b,c,e,f]}
    env.update({'w':w,'t':t,'u':u,'L':L,'kappa':kappa})
    for name,expr in spec['definitions'].items():
        env[name]=s.sympify(expr,locals=env)
    for name,array in [('F',F),('G',G)]:
        if {int(k) for k in spec[name]} != set(array):
            raise AssertionError(f'{name} index mismatch')
        for key,expr in spec[name].items():
            check_zero(s.sympify(expr,locals=env)-array[int(key)],f'compact {name}[{key}]')
    for row in spec['equations']:
        k=row['weight']
        pairs=[[i,j] for i in sorted(F) for j in sorted(G) if i+j==k-1]
        if row['index_pairs'] != pairs:
            raise AssertionError(f'Compact row {k} has missing/extra index pairs')
        checks.append(f'compact all index pairs at weight {k}')
    rows=weight_bracket(F,G)
    for k in [-9,-8,-7,-6,3,4,5,6]:
        check_zero(rows[k],f'forced first-root row {k}')
    for j in range(1,5):
        check_zero(s.rem(s.together(F[-j]).as_numer_denom()[0].subs({ff:s.Symbol('v'+str(n)) for n,ff in enumerate([R,A,C,p,b,c,e,f])}),T**((j+1)//2),w),
                   f'F negative membership {j}')
    for j in range(1,7):
        check_zero(s.rem(s.together(G[-j]).as_numer_denom()[0].subs({ff:s.Symbol('v'+str(n)) for n,ff in enumerate([R,A,C,p,b,c,e,f])}),T**((j+1)//2),w),
                   f'G negative membership {j}')
    equations={str(k):str(s.factor(rows[k]-(kappa if k==0 else 0))) for k in range(-5,3)}
    data={'status':'EXACT_SYSTEM_UNSOLVED','surface':'q^2*r=w*(w-1)',
          'scope':'actual top weights (2,3), minima (-4,-6), minimal angular common root degree six',
          'functions':'R,A,C,p,b,c,e,f are arbitrary polynomials in w; no degree cap',
          'constants':'t,u,kappa nonzero; L arbitrary constant',
          'guards':['R(0)*R(1) != 0','C(0),C(1) in {+1,-1}',
                    'marked two-critical-value constraints of one-shot note 04 must also hold'],
          'common_root':str(hh),'F':{str(k):str(v) for k,v in F.items()},
          'G':{str(k):str(v) for k,v in G.items()},'rows_equals_zero':equations,
          'automatic_zero_rows':[-9,-8,-7,-6,3,4,5,6],
          'decomposability':'F and G are actual Laurent-polynomial coefficient arrays satisfying all B2 divisibility guards. xi=F wedge G; no independent wedge variables.',
          'terminal':'No bracket-one pair or general no-pair theorem is asserted.'}
    (output_dir/'first_root_system.json').write_text(json.dumps(data,indent=2)+'\n')
    checks.append('all eight intervening rows exported without degree cap')


def main()->None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=Path(__file__).parent/'results')
    args=parser.parse_args();args.output_dir.mkdir(parents=True,exist_ok=True)
    decoder_checks();source_coefficient_checks();root_checks();exact_first_root_system(args.output_dir)
    system=args.output_dir/'first_root_system.json'
    result={'status':'PASS','assertions':len(checks),'checks':checks,
            'first_root_system_sha256':hashlib.sha256(system.read_bytes()).hexdigest(),
            'sympy_version':s.__version__,
            'scope':'exact identity replay; all-degree proofs are in notes 01/02; independent review pending',
            'counterexample_found':False,'terminal_producer':'OPEN'}
    (args.output_dir/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2))

if __name__=='__main__':main()
