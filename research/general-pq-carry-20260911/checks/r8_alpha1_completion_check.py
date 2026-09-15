#!/usr/bin/env python3
"""R8-8 exact checks; no Groebner bases; paper proofs carry uniform claims.

Run: python3 r8_alpha1_completion_check.py
The profile tests retain their profile residual explicitly: artificial sparse
profiles are NOT presented as full solutions of the profile equations.
"""
from __future__ import annotations

from collections import defaultdict
from math import factorial, gcd
from time import perf_counter
import sympy as s

r, v = s.symbols("r v")
sigma, tau, chi = s.symbols("sigma tau chi")
CHECKS = 0


def require(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def zero(expr: s.Expr, message: str) -> None:
    require(s.expand(expr) == 0, message)


def jac(f: s.Expr, g: s.Expr) -> s.Expr:
    return s.expand(s.diff(f, r) * s.diff(g, v) - s.diff(f, v) * s.diff(g, r))


def labels_fixed_k(K: int) -> set[tuple[int, ...]]:
    """Exact producer from lemma 1; no determinant-one filter."""
    if K < 1:
        raise ValueError("K must be positive")
    out = set()
    for b in range(3, K + 1):
        if K % b:
            continue
        t = K // b
        for P in s.divisors(b * (b - 1) - 1):
            a, c = P * t, b - 1 - P * t
            if c > a and (b * c - 1) % P == 0:
                out.add((b, a, c, 0, P, K, (b * c - 1) // P))
    for a in range(1, K):
        for t in range(1, (K - 1) // a + 1):
            num, den = K * (a + 1) - t, K - a * t
            if num % den:
                continue
            b = num // den
            if b < 3 or (b * a - 1) % K:
                continue
            P = (b * a - 1) // K
            c = P * t
            if P > 0 and c >= a:
                out.add((b, a, c, 1, P, K, b * t))
    return out


def direct_labels(K: int) -> set[tuple[int, ...]]:
    """Independent central-equation enumeration, over the proved b bound."""
    out = set()
    for b in range(3, K * K):
        for a in range(1, b - 1):
            c = b - 1 - a
            for e in (0, 1):
                if not (c > a or (c == a and e == 1)):
                    continue
                x, y = b * a - e, b * c - 1 + e
                for P in s.divisors(gcd(x, y)):
                    if x // P == K:
                        out.add((b, a, c, e, P, K, y // P))
    return out


def support(b: int, P: int, Q: int, d: int) -> set[tuple[int, int]]:
    if min(b, P, Q, d) <= 0:
        raise ValueError("positive support parameters required")
    R = P + b * Q
    return {(d, b * d)} | {
        (i, h) for i in range(d) for h in range(b * d)
        if R * i - Q * h <= P * d
    }


def coefficient_rows(f: s.Expr, g: s.Expr, b: int,
                     source_scale: s.Expr = chi) -> dict[tuple[int, int], s.Expr]:
    """Exact indexed bilinear rows, for any supplied coefficient polynomials.

    To generate a cluster system, supply symbolic F,G with all allowed free
    coefficients and the chosen exact tied coefficients. No rows are truncated.
    """
    rows = defaultdict(lambda: s.S.Zero)
    for (i, h), fc in s.Poly(f, r, v).terms():
        for (j, k), gc in s.Poly(g, r, v).terms():
            det = i * k - h * j
            if det:
                rows[(i + j - 1, h + k - 1)] += det * fc * gc
    d = b - 2
    for i in range(d + 1):
        for h in range(d + 1 - i):
            z = d - i - h
            mult = factorial(d) // (factorial(i) * factorial(h) * factorial(z))
            rows[(i, h)] -= source_scale * mult * sigma**h * tau**z
    return {key: s.expand(val) for key, val in rows.items() if s.expand(val) != 0}


def normalize(f: s.Expr, g: s.Expr, b: int, m: int, n: int,
              epsilon: s.Expr = s.S.One) -> tuple[s.Expr, s.Expr, s.Expr, dict[int, s.Expr]]:
    """Polynomial gauge slice. Returned data reconstruct the exact input."""
    a = s.Poly(f, r, v).coeff_monomial(1)
    fs = s.expand(f - a)
    gs = s.expand(g)
    hs = {}
    for j in range((n - 1) // m, -1, -1):
        pivot = s.Poly(gs, r, v).coeff_monomial(r**(j * m) * v**(b * j * m))
        hs[j] = pivot / epsilon**(m * j)
        gs = s.expand(gs - hs[j] * fs**j)
    return fs, gs, a, hs


def test_arithmetic() -> None:
    for K in range(2, 10):
        rows = labels_fixed_k(K)
        require(rows == direct_labels(K), f"independent label producer K={K}")
        for b, a, c, e, P, kk, L in rows:
            require(P * kk == b * a - e and P * L == b * c - 1 + e,
                    "central equations")
            require(a + c == b - 1 and gcd(P, b) == 1, "sum and coprimality")
            t = (c if e else a) // P
            require(kk * c - L * a == (-t if e else t), "signed determinant")
            if e:
                require(K - a * t > 0, "strict reverse denominator")
                require(b * (K - a * t) == K * (a + 1) - t, "reverse identity")
            for Q in range(1, 16):
                m, n = K * Q + a, L * Q + c
                require(gcd(m, n) == gcd(t, m if e else n), "exact Q-gcd filter")
                require(P * (m + n) - (P + b * Q - Q) == (P + b * Q) * (b - 2),
                        "Jacobian weight from labels")
    require(labels_fixed_k(3) == {(4, 1, 2, 1, 1, 3, 8), (8, 2, 5, 1, 5, 3, 8)},
            "both K=3 types, including determinant -2")
    for Q in range(1, 101):
        for a, c in ((1, 2), (2, 5)):
            require((8 * Q + c - 1) // (3 * Q + a) == 2, "four gauges for both K=3 types")


def test_gauge_and_rows() -> None:
    for b, P, Q, m, n in ((4, 1, 2, 7, 18), (8, 5, 1, 5, 13)):
        R = P + b * Q
        sf, sg = support(b, P, Q, m), support(b, P, Q, n)
        f = r**m * v**(b * m) + 5 + 2*v + 3*r*v**max(1, R // Q)
        g = r**n * v**(b * n) - 7 + r + 2*v
        require(set(s.Poly(f, r, v).monoms()) <= sf, "F test support")
        require(set(s.Poly(g, r, v).monoms()) <= sg, "G test support")
        q = (n - 1) // m
        a = s.Integer(11)
        fp = f + a
        gp = s.expand(g + 7 + 3*fp + 2*fp**q)
        zero(jac(fp, gp) - jac(f, g), "exact nonlinear gauge Jacobian")
        additions = s.Poly(gp - g, r, v)
        require(set(additions.monoms()) <= sg, "entire nonlinear shear is allowed")
        require(all(R*i-Q*h < P*n for i,h in additions.monoms()), "every tied G coefficient fixed")
        fs, gs, const, hs = normalize(fp, gp, b, m, n)
        zero(fp - fs - const, "slice F reconstruction")
        zero(gp - gs - sum(hs[j]*fs**j for j in hs), "slice G reconstruction")
        require(s.Poly(fs, r, v).coeff_monomial(1) == 0, "F slice pivot")
        for j in range(q + 1):
            require(s.Poly(gs, r, v).coeff_monomial(r**(j*m)*v**(b*j*m)) == 0,
                    "G slice pivot")
        fs2, gs2, _, _ = normalize(fs, gs, b, m, n)
        zero(fs2-fs, "slice idempotence F")
        zero(gs2-gs, "slice idempotence G")
        rows = coefficient_rows(f, g, b)
        assembled = sum(val*r**i*v**h for (i,h),val in rows.items())
        zero(assembled - jac(f,g) + chi*(r+sigma*v+tau)**(b-2), "all indexed rows vs derivatives")
        D = R * (b - 2)
        # Each possible bilinear row, including tied coefficients of weight zero.
        for i,h in sf:
            for j,k in sg:
                if i*k == h*j:
                    continue
                require(P*m-R*i+Q*h + P*n-R*j+Q*k == D-R*(i+j-1)+Q*(h+k-1),
                        "row homogeneity from definitions")
        for i in range(b - 1):
            for h in range(b - 1 - i):
                require(h*(R+Q)+(b-2-i-h)*R == D-R*i+Q*h, "every source-row weight")


def test_boundary() -> None:
    x = r + 1
    u,w,A,B,z0,z1,z2 = s.symbols("u w A B z0 z1 z2")
    f = u*x*v+(A*x+B)*v**2
    g = w*x**2+(z0+z1*x+z2*x**2)*v
    row = s.Poly(jac(f,g) + 2*u*w*(r+v+1)**2, v).coeff_monomial(v)
    xx = s.Symbol("x")
    resonant = s.Poly(s.expand(row.subs(r,xx-1)), xx).coeff_monomial(xx)
    zero(resonant - 4*w*(u-B), "b=4 next-row resonance computed from derivatives")


def test_delayed_defects() -> None:
    for b,Q,ell in ((4,2,1), (4,2,2), (4,4,3), (5,1,2), (6,2,1), (8,4,2)):
        c, R = b-2, b*Q+1
        m,n = (b-1)*Q+1, (b-2)*R
        require(gcd(m,n) == 1, "admissible prefix test label")
        z = r**Q * v**R
        u,w,ue = s.Integer(2),s.Integer(3),s.Integer(5)
        ve = (ell*n+c)*w*ue/((ell*m-c)*u)
        # Sparse jets only: no assertion that these solve the full profile system.
        U,V = u+ue*z**ell+7*z**(ell+1), w+ve*z**ell+11*z**(ell+1)
        f0,g0 = r*v*U, r**c*V
        fl,gl = u*r*v,w*r**c
        df,dg = u*v*(v+1),w*((r+v+1)**c-r**c)
        source = -c*u*w*(r+v+1)**c
        residual = jac(f0+df,g0+dg)-source
        profile_residual = jac(f0,g0)+c*u*w*r**c
        cross = jac(f0-fl,dg)+jac(df,g0-gl)
        zero(residual-profile_residual-cross, "exact repaired-profile identity retaining profile residual")
        zero(jac(fl+df,gl+dg)-source, "bottom contracted model from derivatives")
        terms = s.Poly(residual,r,v).terms()
        require(min(h for (i,h),coef in terms if coef) == ell*R, "first failed full row")
        row = s.Poly(residual,v).coeff_monomial(v**(ell*R))
        predicted = (-u*(c+ell*Q)*ve*r**(c+ell*Q-1)
                     -c*w*(1+ell*R)*ue*r**(1+ell*Q)*((r+1)**(c-1)-r**(c-1)))
        zero(row-predicted, "first failed row from definitions")
        top = s.Poly(row,r).coeff_monomial(r**(c+ell*Q-1))
        factor = (c+ell*Q)*s.Rational(ell*n+c,ell*m-c)+c*(c-1)*(1+ell*R)
        zero(top+w*ue*factor, "noncancellation coefficient")
        require(factor > 0, "positive rational label factor, not profile reality")
        for delta,d in ((df,m),(dg,n)):
            require(set(s.Poly(delta,r,v).monoms()) <= support(b,1,Q,d), "repair inside exact envelope")
            require(all(R*i-Q*h<d for i,h in s.Poly(delta,r,v).monoms()), "repair fixes all ties")


def test_hostile_controls() -> None:
    x,y = r,v
    p = x+y**3
    q = y+p**2
    zero(jac(p,q)-1, "target-shear polynomial automorphism")
    h = x**2*y+y**3+1
    zero(jac(h**3,h**5), "Jacobian-zero composition stays zero")
    C,D = x**2*y*(y+1)**3, x*y*(y+1)
    zero(jac(C,D)-C, "Abhyankar exact control")
    require(jac(C,D) != -chi*(x+y+1)**2, "Abhyankar control is not a source-profile completion")


def main() -> None:
    start = perf_counter()
    test_arithmetic()
    test_gauge_and_rows()
    test_boundary()
    test_delayed_defects()
    test_hostile_controls()
    elapsed = perf_counter()-start
    print(f"PASS: {CHECKS} exact checks in {elapsed:.3f} s; no Groebner bases")
    print("Uniform claims are paper proofs, not extrapolations from these instances.")
    print("Not replayed: repository-specific f+alpha*w, finite-row, and (32,48) fixtures;")
    print("their hypothesis implications are audited in the handoff, not claimed as tests.")
    if elapsed >= 60:
        raise RuntimeError("checker exceeded the requested 60-second budget")


if __name__ == "__main__":
    main()
