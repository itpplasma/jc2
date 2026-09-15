#!/usr/bin/env python3
"""Exact regressions for 005; predictions P13-P16 precede execution.

Additional frozen fixture: h=z^3+z, k=z^4+4*z^2/3+2/9 has
4*h'*k-3*h*k'=8/9 and satisfies the explicit Bezout certificate.
No Groebner basis, numerical roots, or sampling of free parameters.
This is an author checker with direct-expansion oracles, not a review.
"""
from __future__ import annotations
import contextlib
import hashlib
import io
import json
from pathlib import Path
import runpy
import signal
import time
import sympy as sp

START = time.perf_counter()
HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    old = runpy.run_path(str(HERE / 'check_source_defect_obstruction.py'))


def timeout(_signum, _frame):
    raise TimeoutError('New checks exceeded 50 seconds after baseline replay')


if hasattr(signal, 'SIGALRM'):
    signal.signal(signal.SIGALRM, timeout)
    signal.alarm(50)

z, t, lam, a, x, y = sp.symbols('z t lam a x y')
Q = sp.Rational
checks: list[dict[str, object]] = []


def require(label, condition):
    passed = bool(condition)
    checks.append({'label': label, 'pass': passed})
    print(('PASS ' if passed else 'FAIL ') + label, flush=True)
    if not passed:
        raise AssertionError(label)


def equal(label, lhs, rhs=0):
    require(label, sp.expand(lhs-rhs) == 0)


def jac(F, G, v=z, w=t):
    return sp.expand(sp.diff(F,v)*sp.diff(G,w)-sp.diff(F,w)*sp.diff(G,v))


def dual(expr):
    expr = sp.expand(expr)
    return sp.expand(expr.coeff(lam,0)+lam*expr.coeff(lam,1))


def certificate(h, k, m, n, D):
    C = sp.expand(D*(n*sp.diff(h,z)*k-m*h*sp.diff(k,z)))
    Lambda = sp.LC(sp.Poly(k,z))**m/sp.LC(sp.Poly(h,z))**n
    B = sp.expand(k**m-Lambda*h**n)
    p, q = -m*D*sp.diff(k,z)/C, n*D*sp.diff(h,z)/C
    L = m+n-2
    A1 = sp.expand(sum(sp.binomial(L,i)*p**i*q**(L-i)*h**(i-n)*k**(L-i)
                       for i in range(n,L+1)))
    A2 = sp.expand(sum(sp.binomial(L,i)*p**i*q**(L-i)*h**i*k**(n-1-i)
                       for i in range(n)))
    W = sp.expand(A2+A1*k/Lambda)
    I = sp.expand(-D*h*W/C)
    J = sp.expand(D*n*sp.diff(h,z)*W/C-A1/Lambda)
    return C, B, p, q, A1, A2, I, J


h = z*z+1
k = z**3+Q(3,2)*z
fixtures = [
    ('23',h,k,2,3,1,-3),
    ('23-E2',z**4+z,z**6+Q(3,2)*z**3+Q(3,8),2,3,1,Q(9,8)),
    ('23-scaled',2*h,3*k,2,3,2,-36),
    ('34',z**3+z,z**4+Q(4,3)*z*z+Q(2,9),3,4,1,Q(8,9)),
    ('translated',h.subs(z,z+a),k.subs(z,z+a),2,3,1,-3),
]
for name, hh, kk, m,n,D, expected_C in fixtures:
    C,B,p,q,A1,A2,I,J = certificate(hh,kk,m,n,D)
    equal(name+' contact source',C,expected_C)
    equal(name+' original Bezout',p*hh+q*kk,1)
    equal(name+' power Bezout',A1*hh**n+A2*kk**(m-1),1)
    equal(name+' explicit derivative certificate',sp.diff(B,z)*I+B*J,1)
    if name == 'translated':
        Bd,Id,Jd = [dual(e.subs(a,lam)) for e in (B,I,J)]
        equal('dual-number derivative certificate',dual(sp.diff(Bd,z)*Id+Bd*Jd),1)
        require('nilpotent coefficient was retained',Bd.coeff(lam,1)!=0)

# Reuse the recovered algorithm, then compare with direct complete derivatives.
fs,gs,rhos = old['canonical_jet'](h,k,2,3,1,1,{2:lam},4)
equal('quadratic line f2',fs[2],lam*(2*z*z-1)/3)
equal('quadratic line g2',gs[2],lam*z**3)
for j in (1,2,3):
    equal(f'quadratic line rho{j}',rhos[j],0)
equal('quadratic line rho4',rhos[4],-lam**2/3)
FF=sum(fs[j]*t**(2-j) for j in range(5))
GG=sum(gs[j]*t**(3-j) for j in range(5))
BB=sp.expand(k*k-h**3)
fullJ=jac(FF,GG)
fullD=sp.expand(GG**2-FF**3)
for j in range(1,5):
    equal(f'direct reconstructed source row {j}',fullJ.coeff(t,4-j),rhos[j])
    equal(f'direct reconstructed defect row {j}',fullD.coeff(t,6-j),lam if j==2 else 0)
for j in (1,2,5):
    F=t*t*h+lam*(2*z*z-1)*t**(2-j)/3
    G=t**3*k+lam*z**3*t**(3-j)
    equal(f'dual-number complete defect j={j}',dual(G**2-F**3),t**6*BB+lam*t**(6-j))
    equal(f'dual-number complete source j={j}',dual(jac(F,G)),
          -3*t**4+lam*Q(2-j,2)*t**(4-j))
require('first-order direction exists but quadratic class is nonzero',
        dual(rhos[4])==0 and rhos[4]!=0)

# Independent source monomial and inverse-image tests, not contact assumptions.
for H,R,A in [(1,6,0),(2,7,1),(2,7,t**10+2),(4,11,1+t**16)]:
    xt=A+z*t**R
    yt=t**(-H)
    equal(f'map determinant H={H},R={R},A={A}',jac(xt,yt),-H*t**(R-H-1))
    for i in range(4):
        for j in range(4):
            pulled=sp.expand(xt**i*yt**j)
            recovered=sp.expand(pulled.subs(z,(x-A)*t**(-R)))
            equal(f'inverse monomial {H},{R},{A};{i},{j}',recovered,x**i*t**(-H*j))
            # Compare the complete matrix formula, including zero coefficients.
            matrix=sum(sp.binomial(i,b)*z**b*t**(R*b-H*j)*A**(i-b)
                       for b in range(i+1))
            equal(f'binomial image {H},{R},{A};{i},{j}',pulled,matrix)

for m,n,D,H,V in [(2,3,1,1,1),(2,3,1,2,2),(3,4,1,4,2)]:
    alpha,beta=m*D,n*D
    M,S=m*n*D,(m+n)*D
    NF,NG=alpha+H*m*V,beta+H*n*V
    ND,NS=M+H*m*n*V,S+H*(m+n)*V
    F=(z*z+1)*t**alpha+(z+1)*t**(-H*m*V)
    G=(z**3+1)*t**beta+(z*z+3)*t**(-H*n*V)
    for label,expr,shift,bound in [('defect',G**m-F**n,M,ND),
                                  ('source',jac(F,G),S-1,NS)]:
        powers=[term.as_powers_dict().get(t,0) for term in sp.expand(expr).as_ordered_terms()]
        require(f'complete lower bound {label} {m},{n},{D},{H},{V}',
                all(shift-e<=bound for e in powers))
    require(f'defect cutoff dominates all bounds {m},{n},{D},{H},{V}',
            ND>NS and ND>NF and ND>NG)

P=x*x*y*y+x+y
Qsrc=2*x**3*y**3+x*x+y
for Lambda,beta_opp in [(4,0),(1,3)]:
    ds=sp.expand(Qsrc**2-Lambda*P**3)
    equal(f'opposite face beta={beta_opp}',ds.coeff(y,6),beta_opp*x**6)
    tr=sp.expand(ds.subs({x:1+z*t**4,y:t**(-1)}))
    equal(f'translated bottom beta={beta_opp}',tr.coeff(t,-6),beta_opp)
    require(f'cancellation stratum retained beta={beta_opp}',
            sp.degree(ds,y)<6 if beta_opp==0 else sp.degree(ds,y)==6)

K=8
F=t*t*h
G=t**3*k+t**(3-K)
res=sp.expand(jac(F,G)+3*t**4)
equal('finite-prefix exact missed source row',res,2*z*(3-K)*t**(4-K))
require('finite-prefix is not falsely accepted as full source',res!=0)
require('finite-prefix extra row violates the demonstrated support cap',3-K < -3)

if hasattr(signal,'SIGALRM'):
    signal.alarm(0)
summary={'status':'PASS','new_checks':len(checks),'new_failures':0,
         'replayed_baseline_checks':old['summary']['passed'],
         'seconds':round(time.perf_counter()-START,3),
         'scope':'exact finite regressions; no universal H9 or independent review',
         'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'checks':checks}
(HERE/'checker-005-results.json').write_text(json.dumps(summary,indent=2)+'\n')
print(f"TOTAL {len(checks)} NEW PASS, 0 FAIL; baseline {old['summary']['passed']} PASS; {summary['seconds']} seconds")
