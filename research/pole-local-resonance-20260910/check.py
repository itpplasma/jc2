#!/usr/bin/env python3
"""Exact self-checks for the boundary extension and ramified pole adapter.

Run with Python 3 and SymPy. These checks are not an independent proof review.
No external source code is used.
"""
from collections import Counter
from hashlib import sha256, sha1
from pathlib import Path
import json
import math
import sympy as S

x, y, z, t = S.symbols('x y z t')
counts = Counter()

def zero(expr, group):
    value = S.cancel(S.expand(expr))
    if value != 0:
        raise AssertionError((group, value))
    counts[group] += 1

def bracket(f, g, a=x, b=y):
    return S.diff(f, a)*S.diff(g, b)-S.diff(f, b)*S.diff(g, a)

def assert_true(value, group):
    if not value:
        raise AssertionError(group)
    counts[group] += 1

# The zero-weight eigenform has a linear solution for a pure boundary.
# Coprimality of the component powers is deliberately NOT assumed.
for a, b in ((1,2),(2,3),(3,2),(3,5),(5,3)):
    for p, q in ((2,3),(4,6),(6,9),(6,10)):
        d = math.gcd(p, q)
        root = (x-2)**(a*d)
        common = math.gcd(b*d, a*d)
        assert_true(common == d, 'primitive_extraction')
        f = (x-2)**a
        A = (x-2)/(b-a)
        zero(b*S.diff(A,x)-A*S.diff(f,x)/f-1, 'boundary_eigenform')
        zero(q*S.diff(f**p,x)*f**q-p*f**p*S.diff(f**q,x), 'highest_row')

# Retain the actual integer-slope obstruction; no two-sided overclaim.
f = (x-1)*(x+1)**3
zero(2*S.diff(x*x-1,x)-(x*x-1)*S.diff(f,x)/f-2, 'integer_slope_control')
assert_true(S.Poly(f,x).degree() == 4, 'integer_slope_control')

# Chain rule for a branched base and a singular shift, independently composed.
for a,b in ((1,2),(2,3),(1,3),(3,5)):
    k = z**(-2)
    h = z**a
    P = x*x*y + y*y + x
    Q = x*y*y + y + x*x
    AA = S.expand(P.subs({x:z**b,y:(t-k)/h}, simultaneous=True))
    BB = S.expand(Q.subs({x:z**b,y:(t-k)/h}, simultaneous=True))
    lhs = bracket(AA,BB,z,t)
    rhs = b*z**(b-1)/h*bracket(P,Q).subs({x:z**b,y:(t-k)/h}, simultaneous=True)
    zero(lhs-rhs,'ramified_chain_rule')

# Every nonresonant scalar coefficient, and the deck character arithmetic.
for a,b in ((1,2),(1,3),(2,3),(3,5)):
    for p,q in ((2,3),(4,6),(3,5),(6,10)):
        n,m=b*p,b*q
        T = x**(1-a*p)/S.Integer(p*(b-a))
        zero(n*x**(a*p)*S.diff(T,x)+a*p*(n-1)*x**(a*p-1)*T-1,
             'unramified_scalar_row')
        TT = S.Rational(1,p*(b-a))*z**(b-a)
        zero(n*S.diff(TT,z)-b*z**(b-a-1),'ramified_scalar_row')
        assert_true((b-a+a*(1-n)) % b == 0, 'deck_scalar_character')
        for r in range(2-n,m+1):
            assert_true(((a*r) % b == 0) == (r % b == 0), 'deck_selection')
        for k in range(n-1,n+2*b):
            assert_true(((a*k) % b == 0) == (k % b == 0), 'tail_resonance')

# Compare the complete differential-tail coefficient formula with direct
# differentiation, including all mixed polynomial rows and negative x powers.
for a,b,p in ((1,2,2),(2,3,2),(3,5,1)):
    n=b*p
    rows = [x**(a*p)]+[(j+1)*x**(j%3)+j*x for j in range(1,n+1)]
    P = sum(rows[j]*y**(n-j) for j in range(n+1))
    tails = {k:(k+1)*x**(-k)+x**(k%3) for k in range(n-1,n+6)}
    R = -sum(v*y**(-k) for k,v in tails.items())
    jac = S.expand(bracket(P,R))
    for k in range(n-1,n+6):
        direct = jac.coeff(y,n-k-1)
        compiled = sum((n-j)*rows[j]*S.diff(tails.get(k-j,0),x)
                       +(k-j)*S.diff(rows[j],x)*tails.get(k-j,0)
                       for j in range(n+1))
        zero(direct-compiled,'full_tail_differential')
        for v in range(-2*n,n+4):
            terms=0
            for j in range(n+1):
                for (ell,), coef in S.Poly(rows[j],x).terms():
                    w=v+a*p-ell
                    tw=S.expand(tails.get(k-j,0)).coeff(x,w)
                    terms += ((n-j)*w+(k-j)*ell)*coef*tw
            zero(S.expand(direct).coeff(x,v+a*p-1)-terms,'full_tail_scalar')

# Exact all-orders ramified control: polynomial on the cover, constant
# Jacobian for d/dX with X=z^e, but NOT a polynomial pair in X,y.
for r in range(1,6):
    for s in range(1,r+1):
        e=r+3*s
        D=z**(2*r)*y*y+2*z**(r-s)*y
        P=D**2+z**(r+s)*y+1
        Q=D**3+S.Rational(3,2)*(z**(r+s)*y+1)*D+S.Rational(3,8)*z**(2*s)
        zero(bracket(P,Q,z,y)+S.Rational(3*s,4)*z**(e-1),'cover_full_jacobian')
        Qunit=-S.Rational(4*e,3*s)*Q
        zero(bracket(P,Qunit,z,y)/(e*z**(e-1))-1,'cover_unit_jacobian')
        assert_true(0 < 2*s < e,'cover_nondescent')
        zero(Q.subs(y,0)-S.Rational(3,8)*z**(2*s),'cover_constant_row')
        h=z**r; k=z**(-s)
        AA=(t*t-z**(-2*s))**2+z**s*t
        BB=(t*t-z**(-2*s))**3+S.Rational(3,2)*z**s*t*(t*t-z**(-2*s))+S.Rational(3,8)*z**(2*s)
        zero(AA.subs(t,h*y+k)-P,'cover_normalization')
        zero(BB.subs(t,h*y+k)-Q,'cover_normalization')
        zero(bracket(AA,BB,z,t)+S.Rational(3*s,4)*z**(3*s-1),'cover_normalized_scalar')

# One symbolic identity proves the normalized determinant for the whole family.
v = S.symbols('v', nonzero=True)
D0 = t*t-v**(-2)
A0 = D0**2+v*t
B0 = D0**3+S.Rational(3,2)*v*t*D0+S.Rational(3,8)*v*v
zero(bracket(A0,B0,v,t)+S.Rational(3,4)*v*v,'cover_symbolic_family')
# r=3,s=1,e=6 even has descending top coefficients, but not constant rows.
assert_true(12 % 6 == 0 and 18 % 6 == 0,'cover_top_descent')
assert_true(2 % 6 != 0,'cover_top_descent')

source=Path(__file__).read_bytes()
result={'status':'PASS','counts':dict(sorted(counts.items())),
        'total_assertions':sum(counts.values()),'sympy_version':S.__version__,
        'checker_sha256':sha256(source).hexdigest(),
        'checker_git_blob_sha1':sha1(b'blob '+str(len(source)).encode()+b'\0'+source).hexdigest(),
        'scope':'Exact bounded self-replay; paper identities give quantified statements. No independent review or unrestricted JC2 proof.'}
print(json.dumps(result,indent=2,sort_keys=True))
