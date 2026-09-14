#!/usr/bin/env python3
"""Independent exact regression for A3's source-weight obstruction.

Predictions, recorded BEFORE running this checker:
P1. Literal descent, tested by substitution r=xy^3-y, u=1/y, was predicted
    to leave 148 remainder coefficients at m=5 and 300 at m=7. The first
    run REFUTED the second count: 351 ambient coefficients minus rank 57
    gives 294, agreeing with the independently built basis and its rank.
    The corrected assertion below is 294. Every basis vector
    transports through u=w+r; the defining root recurrence recovers A.
P2. At the three squarefree weights the rational homogeneous centralizer
    has dimension one exactly at q in D*Z. The finite grid tested is
    q*=2a+b-mD through nD, m=5,7; pole denominator M^(m+1), numerator
    degree <=3(n+m+1). Source-column augmentation increases rank by one.
    At (2,1) the source operator retains its one-dimensional kernel.
P3. Poles of order >=m at a simple root of M, and poles off M, cannot
    occur in a rational solution of the source equation. M=-v^3 admits the
    predicted rational source solution, so it MUST escape this lemma.
    A squarefree cubic with a different corner weight also escapes:
    F=(r+w)^2+w^3, G=w has J=2(r+w) and weight 6 at (3,2), not D=9.
P4. Independently constructed full P_k, for EVERY k=0,...,n, are polynomial
    and descended on the test inputs. E=r gives a nonconstant small-weight
    remainder that fails a high Jacobian layer, without a lower bound on E.
P5. The descended shape E=A^2*r^4*w^2*(2*r^3-A), A=-rw^3-w^2+r^3,
    has V=M^2*v^2*(1+v^3) at weight (3,2), wt(E)=43. The first l=2
    proper part vanishes at BOTH (5,7),(7,10); the full determinant still
    has an excessive-weight term. This is a control, not a Keller pair.
P6. The n=5 witness has J=5r^2/8, and its n=3 remainder test is nonzero.
    Constant remainders retain nonzero resonant tails and have J=0.
P7. Near-Keller J_11=486r^4; the finite-row and extreme-row controls
    retain their recorded later defects. The completion has exact J but
    fails descent/top forms. Abhyankar has J=C; automorphisms have J=1.
P8. Supporting faces computed from the literal template, in order, are
    e-v^3, b*v-v^3, f-v^3. Their discriminants vanish exactly when the
    corresponding parameter vanishes. Full projected G on supporting
    boundary controls has the predicted angular projection and a NONZERO
    excessive Jacobian coefficient. This also tests the cone input.

All algebra is over QQ or symbolic characteristic zero. No Groebner bases,
repository imports, external data, subprocesses, file writes, or network.
The universal proof is in the note; finite ranks are regressions only.
The default run has a hard 55-second wall-clock limit.
"""
from collections import defaultdict
from fractions import Fraction as Q
from math import comb
import signal
import time

import sympy as sp

r, w, u, x, y, v, sv, qs = sp.symbols("r w u x y v s q")
started = time.monotonic()
checks = 0


def check(ok, label):
    global checks
    if not ok:
        print("FAIL:", label, flush=True)
        raise AssertionError(label)
    checks += 1
    print("PASS:", label, flush=True)


def zero(value):
    return sp.cancel(value) == 0


def clean(p):
    return {k: z for k, z in p.items() if z}


def pdict(expr, variables=(r, w)):
    return {p: Q(c) for p, c in sp.Poly(expr, *variables).terms() if c}


def pexpr(p, variables=(r, w)):
    return sp.Add(*(sp.Rational(c.numerator, c.denominator)
                    * variables[0]**i * variables[1]**j
                    for (i, j), c in p.items()))


def add(p, q, scale=Q(1)):
    out = dict(p)
    for mon, c in q.items():
        out[mon] = out.get(mon, Q(0)) + scale*c
    return clean(out)


def mul(p, q):
    out = defaultdict(Q)
    for (i, j), c in p.items():
        for (k, l), d in q.items():
            out[i+k, j+l] += c*d
    return clean(out)


def power(p, n):
    out = {(0, 0): Q(1)}
    while n:
        if n % 2:
            out = mul(out, p)
        n //= 2
        if n:
            p = mul(p, p)
    return out


def diff(p, coordinate):
    out = {}
    for mon, c in p.items():
        if mon[coordinate]:
            dest = list(mon)
            dest[coordinate] -= 1
            out[tuple(dest)] = c*mon[coordinate]
    return out


def jac(p, q):
    return add(mul(diff(p, 0), diff(q, 1)),
               mul(diff(p, 1), diff(q, 0)), Q(-1))


def shear(p, sign=1):
    """Actual substitution u=w+sign*r on a polynomial coefficient map."""
    out = defaultdict(Q)
    for (i, j), c in p.items():
        assert j >= 0
        for l in range(j+1):
            out[i+j-l, l] += c*comb(j, l)*sign**(j-l)
    return clean(out)


def degree(p, weights):
    return max(i*weights[0]+j*weights[1] for i, j in p)


def face(p, weights):
    d = degree(p, weights)
    return d, sp.Add(*(sp.Rational(c.numerator, c.denominator)*v**j
                      for (i, j), c in p.items()
                      if i*weights[0]+j*weights[1] == d))


def sparse_rank(rows):
    """Exact sparse Gaussian rank, independent of the proposed nullspace."""
    pivots = {}
    for initial in rows:
        row = clean({k: Q(z) for k, z in initial.items()})
        while row:
            pivot = min(row)
            scale = row[pivot]
            if pivot not in pivots:
                pivots[pivot] = {k: z/scale for k, z in row.items()}
                break
            for k, z in pivots[pivot].items():
                row[k] = row.get(k, Q(0))-scale*z
                if not row[k]:
                    del row[k]
    return len(pivots)


def original_image(p):
    """Substitute (xy^3-y)^i*y^-j, collecting ALL Laurent monomials."""
    out = defaultdict(Q)
    for (i, j), c in p.items():
        assert i >= 0
        for k in range(i+1):
            out[k, i+2*k-j] += c*comb(i, k)*(-1)**(i-k)
    return clean(out)


def descends(p, shifted=False):
    lit = shear(p, -1) if shifted else p
    return all(j >= 0 for i, j in original_image(lit))


def remainder_basis(m):
    depth, total = 3*m-4, 4*m-1
    out = []
    for ell in range(total+1):
        for d in range(min(depth, (total-ell)//2)+1):
            out.append({(ell+d, d): Q(1)})
    for h in range(1, total+1):
        z = (h+1)//2
        for d in range(min(depth-h, (total-h)//2)-z+1):
            out.append({(d+k, h+d+k): Q(comb(z, k)) for k in range(z+1)})
    return out


def formal_power(F, k, m, extra=0):
    """Root coefficients from f H'=(k/m) f' H, NOT binomial quotients.

    F=w^(3m)*(-r)^m*f(1/w). Coefficients are finite Laurent polynomials
    in r, held as dictionaries. The recurrence computes the defining
    branch through w^-extra, with no assumption about its polynomiality.
    """
    top = 3*m
    assert {i: c for (i, j), c in F.items() if j == top} == {m: Q((-1)**m)}
    f = [defaultdict(Q) for _ in range(top+1)]
    for (i, j), c in F.items():
        f[top-j][i-m] += c*(-1)**m
    h = [{0: Q(1)}]
    alpha = Q(k, m)
    for d in range(1, 3*k+extra+1):
        hd = defaultdict(Q)
        for i in range(1, min(top, d)+1):
            scale = ((alpha+1)*i-d)/d
            if not scale:
                continue
            for ep, cp in f[i].items():
                for eq, cq in h[d-i].items():
                    hd[ep+eq] += scale*cp*cq
        h.append(clean(hd))
    return {(i+k, 3*k-d): c*(-1)**k
            for d, row in enumerate(h) for i, c in row.items() if c}


def projections(F, m, n):
    return [formal_power(F, k, m) for k in range(n+1)]


def literal_and_spaces():
    a, b, d, e, f, g, h = sp.symbols("a b d e f g h")
    H = r*(r-u)**3
    Alit = H-u**2+a*(r*u**2+u)+b*r**2*u+d*r*u+e*r**3+f*r**2+g*r+h
    Ash = (-r*w**3+(a*r-1)*w**2+((b+2*a)*r**2+(d-2)*r+a)*w
           +(e+b+a)*r**3+(f+d-1)*r**2+(g+a)*r+h)
    check(zero(Alit.subs(u, w+r)-Ash), "P1 literal seven-parameter root and exact shear relabeling")
    original = sp.expand(Alit.subs({r: x*y**3-y, u: 1/y}, simultaneous=True))
    check(original.is_polynomial(x, y), "P1 symbolic root descends by direct original-plane substitution")
    gens = (x*y**3-y, x*y**2, x*y, x)
    predicted = (r, 1+r*(w+r), (w+r)*(1+r*(w+r)), (w+r)**2*(1+r*(w+r)))
    computed = [sp.cancel(z.subs({x: u**2*(1+r*u), y: 1/u}, simultaneous=True)).subs(u, w+r)
                for z in gens]
    check(all(zero(p-q) for p, q in zip(computed, predicted)), "P1 transported descent-ring generators from x,y definitions")
    numeric = pdict(Alit.subs(dict(zip((a,b,d,e,f,g,h), (2,-1,3,1,-2,1,4)))), (r,u))
    for m, dimension in ((3, 50), (5, 148), (7, 294)):
        depth, total = 3*m-4, 4*m-1
        monomials = [(i,j) for i in range(total+1) for j in range(min(depth,total-i)+1)]
        conditions = defaultdict(dict)
        for col, mon in enumerate(monomials):
            for dest, c in original_image({mon: Q(1)}).items():
                if dest[1] < 0:
                    conditions[dest][col] = c
        basis = remainder_basis(m)
        rank = sparse_rank(conditions.values())
        check(len(monomials)-rank == len(basis) == dimension
              and sparse_rank(basis) == dimension
              and all(descends(B) for B in basis),
              f"P1 m={m}: complete {dimension}-dimensional remainder space vs independent descent kernel")
        transported = [shear(B) for B in basis]
        check(all(shear(T,-1) == B and degree(T,(1,1)) <= total
                  and max(j for i,j in T) <= depth
                  for B,T in zip(basis,transported)),
              f"P1 m={m}: every remainder basis vector transported, depth and degree retained")
        E = {}
        for k, B in enumerate(basis):
            E = add(E, B, Q(k % 5-2))
        F = add(power(numeric,m), E)
        check(formal_power(F,1,m) == numeric
              and formal_power(shear(F),1,m) == shear(numeric),
              f"P1 m={m}: defining root recurrence before and after shear on dense literal data")
        assert not descends({(0,1):Q(1)})
    check(True,"P1 ambient monomial u fails descent; m=3 has 50 remainder + 7 root parameters")


def angular_projection(H,m,n):
    """One-variable defining-power recurrence, independent of F's support."""
    poly=sp.Poly(H,v)
    assert poly.degree()==3*m and poly.LC()==(-1)**m
    f=[Q(poly.nth(3*m-i))*(-1)**m for i in range(3*m+1)]
    h=[Q(1)]
    for d in range(1,3*n+1):
        h.append(sum((((Q(n,m)+1)*i-d)*f[i]*h[d-i]
                      for i in range(1,min(3*m,d)+1)),Q(0))/d)
    return sum((sp.Rational(c.numerator,c.denominator)*(-1)**n*v**(3*n-d)
                for d,c in enumerate(h)),sp.Integer(0))


def supporting_faces():
    aa,bb,dd,ee,ff,gg,hh=sp.symbols('aa bb dd ee ff gg hh')
    literal=(r*(r-u)**3-u**2+aa*(r*u**2+u)+bb*r**2*u+dd*r*u
             +ee*r**3+ff*r**2+gg*r+hh)
    # Invert the independently verified triangular parameter relabeling.
    shifted=sp.Poly(sp.expand(literal.subs({bb:bb-2*aa,dd:dd+2,
        ee:ee-bb+aa,ff:ff-dd-1,gg:gg-aa},simultaneous=True).subs(u,w+r)),r,w)
    current=shifted.as_expr()
    for a,b,parameter,M in ((3,2,ee,ee-v**3),(2,1,bb,bb*v-v**3),(3,1,ff,ff-v**3)):
        terms=sp.Poly(current,r,w).terms()
        D=a+3*b
        leading=sp.Add(*(c*v**j for (i,j),c in terms if a*i+b*j==D))
        assert all(a*i+b*j<=D for (i,j),c in terms)
        discriminant=sp.factor(sp.discriminant(M,v))
        expected=4*parameter**3 if a==2 else -27*parameter**2
        check(zero(leading-M) and zero(discriminant-expected),
              f"P8 actual sheared face at {(a,b)}, all zero strata and squarefreeness criterion")
        current=sp.expand(current.subs(parameter,0))
    for m,n in ((5,7),(7,10)):
        instances=[(3,2,-r*w**3-w**2+r**3,r**(3*m)),
                   (2,1,-r*w**3-w**2+r**2*w,r**((5*m-1)//2)*w),
                   (3,1,-r*w**3-w**2+r**2,r**(2*m)),
                   (3*m,3*m-1,-r*w**3-w**2,r**(4*m-1))]
        for a,b,As,Es in instances:
            A,E=pdict(As),pdict(Es)
            F=add(power(A,m),E)
            ps=projections(F,m,n)
            G=dict(ps[n])
            for k in range(n):
                G=add(G,ps[k],Q(k+1,n+1))
            WF,H=face(F,(a,b)); WG,K=face(G,(a,b))
            J=jac(F,G); WJ,L=face(J,(a,b)); D=a+3*b
            expected=sp.Rational(D,a)*(m*H*sp.diff(K,v)-n*sp.diff(H,v)*K)
            check(descends(F,True) and descends(G,True) and WF==m*D and WG==n*D
                  and zero(K-angular_projection(H,m,n)) and zero(L-expected)
                  and WJ==(m+n)*D-a-b and not zero(expected),
                  f"P8 ({m},{n}), {(a,b)}: actual full G, projection, Euler bracket and nonzero boundary defect")


def oracle_operator(m, a, b, M, t, d):
    """Differentiate substituted functions; evaluate at s=1 afterwards."""
    D = a+3*b
    F0 = sv**(m*D)*M**m
    candidate = sv**qs*v**d/M**t
    Jsv = sp.diff(F0,sv)*sp.diff(candidate,v)-sp.diff(F0,v)*sp.diff(candidate,sv)
    return sp.Poly(sp.cancel(Jsv.subs(sv,1)*M**(t+1-m)/m), v, qs)


def operator_rows(columns, q):
    rows = defaultdict(dict)
    for col, poly in enumerate(columns):
        for (degree_v, degree_q), c in poly.terms():
            assert degree_q <= 1
            row = rows[degree_v]
            row[col] = row.get(col,Q(0))+Q(c)*q**degree_q
    return {i: clean(row) for i,row in rows.items()}


def source_and_kernels():
    weights = ((3,2,1-v**3), (2,1,v-v**3), (3,1,1-v**3))
    for m,n in ((5,7),(7,10)):
        for a,b,M in weights:
            D, t = a+3*b, m+1
            threshold = 2*a+b-m*D
            count = 3*(n+t)+1
            columns = [oracle_operator(m,a,b,M,t,d) for d in range(count)]
            for q in range(threshold,n*D+1):
                rank = sparse_rank(operator_rows(columns,q).values())
                assert rank == count-int(q % D == 0), (m,a,b,q,rank)
            check(True, f"P2 ({m},{n}), {(a,b)}: all {n*D-threshold+1} rational kernel weights, every resonance retained")
            t = m-1
            cols = [oracle_operator(m,a,b,M,t,d) for d in range(3*t)]
            rows = operator_rows(cols,threshold)
            rank = sparse_rank(rows.values())
            augmented = {i: dict(row) for i,row in rows.items()}
            augmented.setdefault(0,{})[len(cols)] = Q(-a,m)
            check(sparse_rank(augmented.values()) == rank+1
                  and rank == len(cols)-int(a==2),
                  f"P2 ({m},{n}), {(a,b)}: nonzero source outside exact image; rank {rank}->{rank+1}")
            R = sp.Function('R')(v)
            phi = R/M**(m-1)
            J = sp.diff(sv**(m*D)*M**m,sv)*sp.diff(sv**threshold*phi,v)
            J -= sp.diff(sv**(m*D)*M**m,v)*sp.diff(sv**threshold*phi,sv)
            expected = D*M*sp.diff(R,v)-(a-2*b)*sp.diff(M,v)*R
            check(zero(J.subs(sv,1)/m-expected), f"P2 ({m},{n}), {(a,b)}: source operator from full chain rule")
            for pole in (m,m+1,m+2):
                phi = 1/(v-1)**pole
                J = sp.diff(sv**(m*D)*M**m,sv)*sp.diff(sv**threshold*phi,v)
                J -= sp.diff(sv**(m*D)*M**m,v)*sp.diff(sv**threshold*phi,sv)
                leading = sp.cancel(J.subs(sv,1)*(v-1)**(pole-m+1)).subs(v,1)
                assert leading != 0
            phi = 1/(v-2)**2
            J = sp.diff(sv**(m*D)*M**m,sv)*sp.diff(sv**threshold*phi,v)
            J -= sp.diff(sv**(m*D)*M**m,v)*sp.diff(sv**threshold*phi,sv)
            assert sp.cancel(J.subs(sv,1)*(v-2)**3).subs(v,2) != 0
            check(True, f"P3 ({m},{n}), {(a,b)}: forbidden poles from differentiated rational functions")
        F0 = (-r*w**3)**m
        G0 = (-1)**m*(r**(2-m)*w**(1-3*m)/(5*m)+r**(1-m)*w**(2-3*m)/m)
        J = sp.diff(F0,r)*sp.diff(G0,w)-sp.diff(F0,w)*sp.diff(G0,r)
        check(zero(J+r+w), f"P3 m={m}: repeated cubic permits the exact rational source, no polynomiality inferred")
    F=pdict((r+w)**2+w**3)
    G=pdict(w)
    W,M=face(F,(3,2))
    check(jac(F,G)==pdict(2*(r+w)) and W==6 and zero(M-(1+v**3))
          and sp.gcd(M,sp.diff(M,v))==1,
          "P3 exact polynomial pair with squarefree cubic: different D escapes the fixed-corner lemma")


def full_projections():
    A = pdict(-r*w**3-w**2+r**3)
    for m,n in ((5,7),(7,10)):
        for constant in (False,True):
            E = {(0,0):Q(1)} if constant else {(1,0):Q(1)}
            F = add(power(A,m),E)
            ps = projections(F,m,n)
            check(all(all(i>=0 and j>=0 for i,j in P) and descends(P,True) for P in ps)
                  and ps[1]==A and ps[m]==F
                  and all({mon:c for mon,c in P.items() if sum(mon)==4*k}
                          =={(k,3*k):Q((-1)**k)} for k,P in enumerate(ps)),
                  f"P4 ({m},{n}), E={'1' if constant else 'r'}: every actual P_k polynomial and descended")
            G = dict(ps[n])
            for k in range(n):
                G = add(G,ps[k],Q(1,k+1))
            J = jac(F,G)
            if constant:
                tail = formal_power(F,n,m,extra=3*(m*2-n))
                negative = {mon:c for mon,c in tail.items() if mon[1]<0}
                p = 2*m-n
                predicted = Q(n,m)*(Q(n,m)-1)/2*(-1)**p
                check(not J and negative.get((-p,-3*p))==predicted and predicted!=0,
                      f"P6 ({m},{n}): composition has J=0 and nonzero retained resonance at w^-{3*p}")
            else:
                check(J and all(degree(J,(a,b))>a for a,b in ((3,2),(2,1),(3,1))),
                      f"P4 ({m},{n}): all lower modes retained; small nonconstant E fails an actual high weight")
        B = mul(pdict(r**4*w**2), add(pdict(2*r**3), A, Q(-1)))
        E = mul(power(A,2), B)
        F = add(power(A,m),E)
        P = formal_power(F,n,m)
        J = jac(F,P)
        L,V = face(E,(3,2))
        M = 1-v**3
        p = 2*m-n
        check(descends(E,True) and degree(E,(1,1))<=4*m-1
              and max(j for i,j in E)<=3*m-4 and L==43
              and zero(V-M**2*v**2*(1+v**3))
              and sp.rem(sp.Poly(V**2,v),sp.Poly(M**p,v)).is_zero
              and formal_power(F,1,m)==A and all(i>=0 for i,j in P) and descends(P,True)
              and J and degree(J,(3,2))>3,
              f"P5 ({m},{n}): descended leading-digit survivor; full P_n gives excessive Jacobian weight {degree(J,(3,2))}")


def hostile_controls():
    A = pdict(r*(r-u)**3-(u-r)**2,(r,u))
    B = pdict(r*(u-r)+sp.Rational(1,3),(r,u))
    F = add(power(A,2),B)
    G = add(formal_power(F,5,2),A,Q(-5,24))
    J = jac(F,G)
    sig = sp.rem(sp.Poly(pexpr(B)**2,w,domain=sp.QQ.frac_field(r)),
                 sp.Poly(pexpr(A),w,domain=sp.QQ.frac_field(r)))
    check(J=={(2,0):Q(5,8)} and descends(F) and descends(G)
          and sig.nth(2)==r**2 and shear(A)==pdict(-r*w**3-w**2),
          "P6 n=5 witness: exact J=5r^2/8, descent and nonzero n=3 remainder control")
    C, D = x**2*y*(y+1)**3, x*y*(y+1)
    check(zero(sp.diff(C,x)*sp.diff(D,y)-sp.diff(C,y)*sp.diff(D,x)-C),
          "P7 Abhyankar: J=C, not the prescribed low-weight source")
    P, Qauto = x+y**16, y+(x+y**16)**2
    chartP = sp.expand(P.subs({x:u**2*(1+r*u),y:1/u},simultaneous=True))
    check(zero(sp.diff(P,x)*sp.diff(Qauto,y)-sp.diff(P,y)*sp.diff(Qauto,x)-1)
          and not chartP.is_polynomial(r,u),
          "P7 genuine automorphism: J=1 and failure of this polynomial chart input")
    alpha = sp.Rational(2)
    Fc = pdict(r**8+alpha*w)
    Gc = pdict(r**9+sp.Rational(9,8)*alpha*r*w)
    check(jac(shear(Fc),shear(Gc))==pdict(-sp.Rational(9,2)*(r+w))
          and not descends(Fc) and degree(Fc,(1,1))==8,
          "P7 completion f+alpha*w: exact shifted source and failed descent/top form")
    for N in (0,1,2,3,4):
        sn=w*(1-(-r*w)**(N+1))
        Fn=pdict(r**8+alpha*sn)
        Gn=pdict(r**9+sp.Rational(9,8)*alpha*r*sn)
        target=-sp.Rational(9,2)*(w+(N+3)*(-1)**N*r**(N+1)*w**(N+2)
                                  +(N+2)*r**(2*N+2)*w**(2*N+3))
        assert jac(Fn,Gn)==pdict(target) and descends(Fn) and descends(Gn)
        assert Fn.get((7,1),0)==0
    check(True,"P7 finite-row family N=0..4: descent, later defects, missing prescribed leading coefficient")
    H=r**4-3*r**3*w+3*r**2*w**2-3*r**2-r*w**3+6*r*w-w**2+3
    h=r**4-3*r**2+3
    f,g=h**2,h**3+r**3
    U,V=sp.cancel(sp.diff(f,r)/r),sp.cancel(sp.diff(g,r)/r)
    ac=sp.expand((1-sp.Rational(3,4)*r)*U-sp.expand(H**2).coeff(w,1))
    bc=sp.expand((1-sp.Rational(3,4)*r)*V-sp.expand(H**3).coeff(w,1))
    E=-(144*r**5-115*r**4-432*r**3+276*r**2+216*r-117)/4
    D=-sp.Rational(3,32)*(960*r**9-860*r**8-5760*r**7+4704*r**6
                        +13824*r**5-9996*r**4-15552*r**3+9504*r**2+5169*r-3108)
    def lift1(z):
        return z*w+z.subs(r,0)*r*w**2
    def lift2(z):
        return z*w**2+(z.subs(r,0)*r+sp.diff(z,r).subs(r,0)*r**2)*w**3
    Fn=pdict(H**2+lift1(ac)+lift2(E))
    Gn=pdict(H**3+r**3+lift1(bc)+lift2(D))
    J=jac(Fn,Gn)
    row11={i:c for (i,j),c in J.items() if j==11}
    check(row11=={4:Q(486)} and all(j<12 for i,j in J)
          and J.get((0,2))==Q(-1683,8) and descends(Fn) and descends(Gn),
          "P7 (32,48) near-Keller: full determinant retains J_11=486r^4 and row-2 defect")
    tau=sp.symbols('tau')
    relation=6*tau**2-5*tau+324
    Fe=f+U*w+(20*r**4-54*r**2+30+tau*U)*w**2+((30-36*tau)*r+36*r**2)*w**3
    Ge=g+V*w+(9*(r**2-1)*(6*r**2-11)*h+tau*V)*w**2+((297-162*tau)*r+(162+3*tau)*r**2)*w**3
    Je=sp.Poly(sp.diff(Fe,r)*sp.diff(Ge,w)-sp.diff(Fe,w)*sp.diff(Ge,r),w)
    check(zero(Je.nth(5)-54*r**2*relation)
          and zero(Je.nth(2).subs(r,0)-36*(9*tau-5))
          and sp.gcd(relation,9*tau-5)==1,
          "P7 extreme-row control: both quadratic roots retain nonzero row 2")


def main():
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("55-second cap")))
    signal.alarm(55)
    literal_and_spaces()
    supporting_faces()
    source_and_kernels()
    full_projections()
    hostile_controls()
    signal.alarm(0)
    print(f"PASS: {checks} blocks in {time.monotonic()-started:.2f}s; fixed regressions, not a universal computational proof.")


if __name__ == '__main__':
    main()
