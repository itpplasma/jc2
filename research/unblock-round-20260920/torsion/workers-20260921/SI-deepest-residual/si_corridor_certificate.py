#!/usr/bin/env python3
"""Exact corridor certificate for the C/293 three-ray star with p = t^4 + 4t
and an arbitrary REAL polynomial q whose only bad point is t = -1.

Rays in the x-plane: x = zeta^k u, u in [-3, 0], k = 0, 1, 2 (zeta^3 = 1).
Parameters on ray k: t = zeta^k z with z^4 + 4z = u.  With s = z_- + z_+
(the two real z-roots), s in [-2, -rho], rho = 4^(1/3):
    v = (s^3+4)/(2s), w = (s^3-4)/(2s), u = -v w,
    z_+- = (s +- d)/2,  d^2 = -(s^3+8)/s,
    z_3,4 = -s/2 +- i b,  b^2 = (s^3-8)/(4s).
Certificates (all exact, real-root counting over QQ):
  C1  x = 0 regular (no node value at 0; fold values are -3 zeta^k).
  C2  no node value on the real corridor [-3, 0].
  C3  no node value on the two rotated rays.
  C4  on each rotated ray the chord [Y_-, Y_+] between the two real-branch
      punctures has BOTH other punctures off its supporting line for every
      s in (-2, -rho]:  N(s) := Norm_{Q(sqrt3)/Q}(G_3 G_4) != 0, where
      G_j = Im[(Y_j - Y_-) conj(Y_+ - Y_-)].
  C5  the three spines at x = 0 meet only at Y_0 = q(0).
Worker SI-deepest-residual, 21 Sep 2026.  Evidence only.
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'sage'))
import sympy
from sympy import symbols, Poly, QQ, Rational, I, expand, sqf_part, resultant, diff, gcd, factor_list
from deepest_separation_directions import T

s, b, d, w3, ii, x, rho = symbols('s b d w3 ii x rho')
P = T**4 + 4*T
REL = {w3: 3, ii: -1}                      # squares
B2 = (s**3 - 8) / (4*s)                    # b^2
D2 = -(s**3 + 8) / s                       # d^2
RHO_UB = Rational(-15874, 10000)           # -rho = -1.58740105... < -1.5874

def reduce_poly(expr):
    """Reduce a polynomial in (ii, w3, b, d) with coefficients in QQ(s) using
    ii^2=-1, w3^2=3, b^2=B2, d^2=D2.  Returns dict monomial(exps ii,w3,b,d)->coeff."""
    Pe = Poly(expand(expr), ii, w3, b, d, domain=QQ.frac_field(s))
    out = {}
    for (ei, ew, eb, ed), c in Pe.terms():
        c = sympy.sympify(c.as_expr()) if hasattr(c, 'as_expr') else sympy.sympify(c)
        c = c * (-1)**(ei // 2) * 3**(ew // 2) * B2**(eb // 2) * D2**(ed // 2)
        key = (ei % 2, ew % 2, eb % 2, ed % 2)
        out[key] = sympy.cancel(out.get(key, 0) + c)
    return {k: v for k, v in out.items() if v != 0}

def zeta_pow(k):
    return [1, (-1 + ii*w3)/2, (-1 - ii*w3)/2][k % 3]

def chord_norm(q, k):
    """N(s) = Norm(G_3*G_4) as a rational function of s, on ray k."""
    zk, zkc = zeta_pow(k), zeta_pow(-k)
    zp, zm = (s + d)/2, (s - d)/2
    Yp, Ym = q.subs(T, zk*zp), q.subs(T, zk*zm)
    Ypc, Ymc = q.subs(T, zkc*zp), q.subs(T, zkc*zm)       # complex conjugates (q real, s,d real)
    G = {}
    for j, sign in ((3, 1), (4, -1)):
        z3 = -s/2 + sign*ii*b
        Yj = q.subs(T, zk*z3)
        E = expand((Yj - Ym) * (Ypc - Ymc))
        red = reduce_poly(E)
        # imaginary part: coefficient of ii^1 (w3 may remain)
        G[j] = sum(v * w3**kk[1] * b**kk[2] * d**kk[3] for kk, v in red.items() if kk[0] == 1)
    prod = reduce_poly(expand(G[3] * G[4]))
    assert all(kk[0] == 0 and kk[2] == 0 and kk[3] == 0 for kk in prod), prod.keys()
    A = prod.get((0, 0, 0, 0), 0); Bw = prod.get((0, 1, 0, 0), 0)   # G3 G4 = A + Bw*sqrt3
    N = sympy.cancel(A**2 - 3*Bw**2)
    return N, (A, Bw)

def count_roots_interval(f_expr, var, lo, hi):
    num, den = sympy.fraction(sympy.cancel(f_expr))
    fp = Poly(num, var, domain=QQ)
    return fp, fp.count_roots(lo, hi)

def certify(q, verbose=True):
    """q: sympy expr in T with rational coefficients.  Returns dict of results."""
    out = {}
    u_ = symbols('u')
    A_ = sympy.cancel((P - P.subs(T, u_)) / (T - u_)); B_ = sympy.cancel((q - q.subs(T, u_)) / (T - u_))
    res = Poly(resultant(A_, B_, u_), T)
    Rpart = sympy.Integer(1)
    for h, e in factor_list(res.as_expr(), T)[1]:
        if not (Poly(h, T).degree() == 1 and h.subs(T, -1) == 0): Rpart *= h**e
    Bx = Poly(sqf_part(resultant(Rpart, P - x, T)), x, domain=QQ)
    out['C1_B0_nonzero'] = Bx.eval(0) != 0
    out['C2_real_corridor_nodes'] = Bx.count_roots(-3, 0)
    # C3: |B(zeta u)|^2 = B(zeta u) B(zeta^2 u): zeta u and zeta^2 u are conjugate, so this is real
    Bz = expand(Bx.as_expr().subs(x, (-1 + ii*w3)/2 * s) * Bx.as_expr().subs(x, (-1 - ii*w3)/2 * s))
    red = reduce_poly(Bz)
    assert set(red.keys()) <= {(0, 0, 0, 0)}, red.keys()
    Babs = Poly(red[(0, 0, 0, 0)], s, domain=QQ)
    out['C3_ray_nodes'] = Babs.count_roots(-3, 0)
    # C4 on rays k = 1, 2
    for k in (1, 2):
        N, _ = chord_norm(q, k)
        num, den = sympy.fraction(N)
        Np = Poly(num, s, domain=QQ)
        # factor out (s+2)^m (fold: chord degenerate), check cofactor
        m = 0
        while Np.eval(-2) == 0:
            Np = Poly(sympy.quo(Np.as_expr(), s + 2), s, domain=QQ); m += 1
        out[f'C4_ray{k}_fold_order'] = m
        out[f'C4_ray{k}_degN'] = Np.degree()
        out[f'C4_ray{k}_roots_in_[-2,-1.5874]'] = Np.count_roots(-2, RHO_UB)
        out[f'C4_ray{k}_den_roots'] = Poly(den, s, domain=QQ).count_roots(-2, RHO_UB) if Poly(den, s).degree() > 0 else 0
    # C5: spines at x=0, Y_0=q(0), Y_k = q(-rho zeta^k); rho^3 = 4
    Y = {k: expand(q.subs(T, -rho*zeta_pow(k))) for k in range(3)}
    Y0 = q.subs(T, 0)
    def reduce_rho(expr):
        Pe = Poly(expand(expr), ii, w3, rho, domain=QQ)
        acc = {}
        for (ei, ew, er), c in Pe.terms():
            c = c * (-1)**(ei // 2) * 3**(ew // 2) * 4**(er // 3)
            key = (ei % 2, ew % 2, er % 3)
            acc[key] = acc.get(key, 0) + c
        return {k_: v for k_, v in acc.items() if v != 0}
    for a, c_ in ((0, 1), (0, 2), (1, 2)):
        Yac = expand(Y[c_].subs(ii, -ii))            # conjugate
        prod = reduce_rho((Y[a] - Y0) * (Yac - Y0))
        im_part = {k_: v for k_, v in prod.items() if k_[0] == 1}
        re_part = {k_: v for k_, v in prod.items() if k_[0] == 0}
        out[f'C5_spines_{a}{c_}_Im_nonzero'] = len(im_part) > 0
        if not im_part:
            val = sum(v * 3**Rational(k_[1], 2) * 4**Rational(k_[2], 3) for k_, v in re_part.items())
            out[f'C5_spines_{a}{c_}_Re_sign'] = sympy.sign(sympy.N(val, 50))
    if verbose:
        for k_, v in out.items(): print(f"   {k_}: {v}")
    ok = (out['C1_B0_nonzero'] and out['C2_real_corridor_nodes'] == 0 and out['C3_ray_nodes'] == 0
          and all(out[f'C4_ray{k}_roots_in_[-2,-1.5874]'] == 0 and out[f'C4_ray{k}_den_roots'] == 0 for k in (1, 2))
          and all(out.get(f'C5_spines_{a}{c_}_Im_nonzero') or out.get(f'C5_spines_{a}{c_}_Re_sign') == -1
                  for a, c_ in ((0, 1), (0, 2), (1, 2))))
    out['CERTIFIED'] = ok
    if verbose: print("   CERTIFIED:", ok)
    return out

if __name__ == '__main__':
    from si_residual_folds import residual_member
    import time
    for sdeg in [int(a) for a in sys.argv[1:]] or [5]:
        t0 = time.time()
        q, Qt, k, free, top = residual_member(sdeg, lam=0)
        print(f"=== s={sdeg}: q = {q}")
        certify(q)
        print(f"   time {time.time()-t0:.1f}s")
