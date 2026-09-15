#!/usr/bin/env python3
"""Exact all-s certificate for the THREE-variable cyclic prefix, d=3s>=9.

This does not assert CI for the unrestricted prefix. It proves the cyclic
section and the rank-56 finite-free cover formed by its three literal rows.
Python 3 / SymPy. No networking, numerical roots, or optional CAS required.
"""
from __future__ import annotations
import hashlib
import json
import time
from functools import reduce
import sympy as sp
from sympy import QQ
from sympy.polys.rings import ring


def certificate() -> dict:
    started = time.monotonic()
    K = QQ.frac_field('w')
    w = K.gens[0]
    R, u, v, m = ring('u,v,m', K)
    lam = K.convert(3)/(4*(3-2*w))
    scale = w*w/9
    zero = R.zero

    def add(a, b):
        return [(a[i] if i < len(a) else zero) +
                (b[i] if i < len(b) else zero)
                for i in range(max(len(a),len(b)))]

    def mul(a,b):
        out = [zero for _ in range(len(a)+len(b)-1)]
        for i, x in enumerate(a):
            for j, z in enumerate(b):
                if x and z:
                    out[i+j] += x*z
        return out

    def times(a,z):
        return [x*z for x in a]

    q = [m,v,u,R.one]
    q2 = mul(q,q)
    q3 = mul(q2,q)
    q4 = mul(q2,q2)

    def error(a):
        da = [x*(scale*i) for i,x in enumerate(a)]
        terms = [times(mul(a,a),6),times(mul(a,da),-4),
                 times(mul(a,q2),-3),times(mul(a,q),3*m),
                 times(q4,K.convert(3)/8),times(q3,-3*m/4)]
        return reduce(add,terms,[])

    a = [zero for _ in range(7)]
    a[6] = R(lam)
    pivots = []
    for j in range(5,0,-1):
        pivot = (12-4*scale*(6+j))*lam-3
        a[j] = -error(a)[6+j]/pivot
        pivots.append(pivot)
    a[0] = -m*m/4
    E = error(a)
    assert all(not E[j] for j in range(7,13))
    assert not E[0]

    # Independent oracle: multivariate multiplication of the ORIGINAL square,
    # rather than the expanded equation or the coefficient-array routine.
    S,Z,U,V,M = ring('Z,u,v,m',K)
    def lift(p):
        return S.from_dict({(0,)+mo:co for mo,co in p.items()})
    A = sum((lift(ai)*Z**i for i,ai in enumerate(a)), S.zero)
    Q = Z**3+U*Z**2+V*Z+M
    B = M*Q/4
    original = 6*(A-Q**2/4+B)**2-4*scale*Z*A*A.diff(Z)-6*B**2
    reconstructed = sum((lift(e)*Z**i for i,e in enumerate(E)), S.zero)
    assert original == reconstructed

    f6,f7,f8 = E[6],E[5],E[4]
    for p,weight in zip((f6,f7,f8),(6,7,8)):
        assert all(i+2*j+3*k == weight for i,j,k in p)
    gamma = f6.coeff(m*m)
    assert gamma == -(w-3)*(3*w**3-8*w*w+9)/(6*(w-2)**2*(2*w-3))
    phi = f6/gamma
    def cm(p,k):
        return R.from_dict({(i,j,0):co for (i,j,e),co in p.items() if e==k})
    r7 = f7-cm(f7,2)*phi
    r8 = f8-cm(f8,2)*phi
    ell,h = cm(phi,1),cm(phi,0)
    a7,b7,a8,b8 = cm(r7,1),cm(r7,0),cm(r8,1),cm(r8,0)
    assert r7 == a7*m+b7 and r8 == a8*m+b8
    N = b7*b7-ell*a7*b7+h*a7*a7
    C = a7*b8-b7*a8
    assert N == a7*a7*phi-(a7*m+ell*a7-b7)*r7
    assert C == a7*r8-a8*r7

    # All rational parameter denominators in these necessary consequences
    # are products of the following explicitly nonvanishing factors.
    W,X = sp.symbols('w v')
    allowed = [sp.Poly(e,W,domain=QQ) for e in
               (W,W-2,W-3,2*W-3,4*W-9,5*W-9,7*W-18,
                11*W-18,3*W**3-8*W**2+9)]
    denominators = [co.denom for p in (*a,f6,f7,f8,phi,r7,r8,N,C)
                    for co in p.values()]
    den = reduce(lambda x,z:x.lcm(z),denominators)
    denp = sp.Poly(den.as_expr(),W,domain=QQ)
    for f in allowed:
        while denp.degree() >= f.degree() and denp.rem(f).is_zero:
            denp = denp.exquo(f)
    assert denp.degree() == 0 and not denp.is_zero

    # Clear denominators and parameter content, then take u=1.
    def primitive(p):
        den = reduce(lambda x,z:x.lcm(z),(co.denom for co in p.values()))
        nums = {mo:co.numer*den.exquo(co.denom) for mo,co in p.items()}
        content = reduce(lambda x,z:x.gcd(z),nums.values())
        assert sp.Poly(content.as_expr(),W).monic() == sp.Poly(W**4,W,domain=QQ)
        e = sum((co.exquo(content).as_expr()*X**mo[1]
                 for mo,co in nums.items()),sp.S.Zero)
        pp = sp.Poly(e,X,W,domain=QQ).clear_denoms(convert=True)[1]
        return pp.primitive()[1]

    F,H = primitive(N),primitive(C)
    assert F.degree_list() == (7,30) and H.degree_list() == (6,24)
    resultant = sp.Poly(sp.resultant(F.as_expr(),H.as_expr(),X),W,domain=QQ)
    resultant = resultant.clear_denoms(convert=True)[1].primitive()[1]
    assert resultant.degree() == 348
    L = sp.Poly((4*W-9)**6*(7*W-18)**6*(2*W-3)**16*
                (5*W-9)**42*(11*W-18)**84,W,domain=QQ)
    cubic = sp.Poly(110*W**3-534*W**2+855*W-486,W,domain=QQ)
    remaining = sp.Poly(resultant,domain=QQ).exquo(L*cubic)
    P44 = remaining.gcd(remaining.diff()).monic()
    P103 = remaining.exquo(P44*P44)
    assert P44.degree() == 44 and P103.degree() == 103
    assert L*cubic*P44**2*P103 == sp.Poly(resultant,domain=QQ)

    # Gauss lemma + finite-field Frobenius gives a short independent
    # certificate that no remaining factor has an algebraic root of
    # degree 1 or 2 over Q. In particular w=+/-3*sqrt(s) cannot be a root.
    def no_small_factor(p,prime):
        p = p.clear_denoms(convert=True)[1].primitive()[1]
        assert int(p.LC()) % prime
        fp = sp.Poly(p,W,modulus=prime)
        x = sp.Poly(W,W,modulus=prime)
        n = prime*prime
        val = sp.Poly(1,W,modulus=prime)
        base = x
        while n:
            if n & 1:
                val = (val*base).rem(fp)
            base = (base*base).rem(fp)
            n >>= 1
        g = fp.gcd(val-x)
        assert g.degree() == 0
        return {'degree':p.degree(),'prime':prime,'frobenius_gcd_degree':0}
    modular = [no_small_factor(cubic,7),no_small_factor(P44,23),
               no_small_factor(P103,43)]

    # The omitted u=0 stratum is NOT treated by dehomogenization.
    def u_zero(p):
        return R.from_dict({mo:co for mo,co in p.items() if mo[0]==0})
    delta = 3*w*w*(14*w*w-36*w+27)/(2*(4*w-9)*(5*w-9)**3)
    rho = 3*w*w*(110*w**3-534*w*w+855*w-486)/(
        4*(w-2)*(4*w-9)*(5*w-9)**2*(7*w-18))
    assert u_zero(f6) == gamma*m*m+delta*v**3
    assert u_zero(f7) == rho*v*v*m
    assert sp.discriminant(14*W*W-36*W+27,W) == -216
    # gamma,delta,rho are nonzero on the asserted parameters; f7 forces
    # v=0 or m=0, and f6 then forces the other to vanish.

    # CI Hilbert numerator, in the rescaled grading (1,2,3).
    z = sp.symbols('z')
    hilbert = sp.cancel((1-z**6)*(1-z**7)*(1-z**8)/
                        ((1-z)*(1-z**2)*(1-z**3)))
    hp = sp.Poly(hilbert,z)
    assert hp.degree() == 15 and hp.eval(1) == 56
    return {'status':'PASS','scope':'cyclic 3-variable prefix, d=3s, s>=3',
            'not_proved':'unrestricted all-d CI, b-rigidity, or B16 emptiness',
            'literal_rows':['R_(6s)','R_(7s)','R_(8s)'],
            'resultant_degree':348,'remaining_factor_certificates':modular,
            'section_length':56,'section_top_weight':'15s',
            'full_three_row_cover_rank':56,
            'resultant_sha256':hashlib.sha256(json.dumps(
                [str(c) for c in resultant.all_coeffs()],separators=(',',':')).encode()).hexdigest(),
            'seconds':round(time.monotonic()-started,3)}

if __name__ == '__main__':
    print(json.dumps(certificate(),indent=2))
