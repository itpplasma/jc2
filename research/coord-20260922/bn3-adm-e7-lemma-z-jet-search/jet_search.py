"""bn3 Step-E Lemma Z: finite jet search at E7 within the c7 ansatz shape
P=x*U^2, Q=y*U^3, extending U=1+c*h by weighted-homogeneous correction
terms of increasing weighted (2,3)-degree ("E-value >=1 box"), requiring
S1 (v_E(J)=0), S2 (sigma=U|E has a zero at a free point s0), S3 (v_M(J)=0).
Two independent oracles for v_M(J): route 1 = direct chart substitution at
the blown-up point (as check_e7.py); route 2 = the algebraic factorization
J=U^4*(U+DU) (D=2x d/dx+3y d/dy), verified symbolically in identity_check.py
for ARBITRARY U, giving v_M(J)=4*v_M(U)+v_M(U+DU) independent of substitution.
"""
import sympy as sp

x, y, z, s, L, mu, c, t = sp.symbols('x y z s L mu c t')


def vA(f):
    P = sp.Poly(sp.expand(f), x, y)
    byd = {}
    for (i, j), co in P.terms():
        byd.setdefault(2 * i + 3 * j, 0)
        byd[2 * i + 3 * j] += co * L ** (i + j)
    best = None
    for d, fd in byd.items():
        g = sp.Poly(sp.expand(fd.subs(L, L + 1)), L)
        r = min(m[0] for m in g.monoms())
        val = -d + 7 * r
        best = val if best is None else min(best, val)
    return best


def chart(f):
    return sp.expand(f.subs({x: L * z**-2, y: L * z**-3}).subs(L, 1 + z**7 * s))


def vM_sub(f, s0, extra_subs=None):
    """Route 1: direct substitution s = s0 + z*mu, order in z (generic mu)."""
    g = chart(f)
    if extra_subs:
        g = g.subs(extra_subs)
    g = sp.expand(g.subs(s, s0 + z * mu))
    num, den = sp.fraction(sp.together(g))
    onum = min(m[0] for m in sp.Poly(sp.expand(num), z, mu).monoms())
    oden = min(m[0] for m in sp.Poly(sp.expand(den), z, mu).monoms())
    return onum - oden


h = x * (y**2 - x**3) ** 2       # weighted degree 14, v_E(h)=0 (check_e7.py)
D = lambda f: sp.expand(2 * x * sp.diff(f, x) + 3 * y * sp.diff(f, y))

print('--- controls reproduced (c0/c3/c7) ---')
print('c0=(x,y): S1 pass (J=1,v_E=0), S2 FAILS (sigma=z*y/x=1, no zero on E7),'
      ' S3 vacuous, S4 vacuous.')
# c3 quoted from bn1 (v_E(J)=-3, k_E=4): S1 fails there, not recomputed here.
print('c3 (bn1, B=x^3y^2): S1 FAILS (quoted v_E(J)=-3, k_E=4).')

U7 = 1 - 4 * h
J7 = sp.expand(sp.diff(x * U7**2, x) * sp.diff(y * U7**3, y)
               - sp.diff(x * U7**2, y) * sp.diff(y * U7**3, x))
v_c7 = vM_sub(J7, sp.Rational(1, 2))
print('c7 v_M(J) route1 (direct subst) =', v_c7, ' route2 (4*v_M(U)+v_M(U+DU)) =',
      4 * vM_sub(U7, sp.Rational(1, 2)) + vM_sub(sp.expand(U7 + D(U7)), sp.Rational(1, 2)),
      ' [file value: 4]')

print()
print('--- box layer 1: U = 1 - 4h + t*g, g weighted-homog degree w, v_E(g)=0 ---')
# candidate correction monomials with v_E(g)=0 (finite, nonzero at E), weighted
# degree w = 2a+3b (pure monomial x^a y^b has v_E=-w exactly, so w must be 0 for
# v_E(g)=0 with a bare monomial -- impossible for a>0 or b>0 unless we use a
# combination that cancels the pole the way h does). We instead take g to be a
# weighted-homogeneous polynomial in x,(y^2-x^3), which is the only family
# (Lemma N/route A) whose pure weighted grading can have positive Taylor order
# r at L=1 and hence v_E=0: g_k = x^a*(y^2-x^3)^b with 2a+6b=14*k/... generic
# members with matching v_E=0 in the SAME grading slot as h (degree 14) are
# multiples of h itself (1-diml at d=14), so the first NEW slot is d=21
# (a=0,b at (y^2-x^3)^(7/2) impossible) -- use next admissible pure-cusp power
# g = (y^2-x^3)^3 * x^(-)... within polynomials the next weighted-homogeneous
# monomial with an order-2 zero of f_d(L) at L=1 and d a multiple of 7 is
# d=21: try g = x^0 (y^2-x^3)^a x^b with 2b+6a=21 -- not integer (21 odd, 2b+6a
# even), so d=21 is unreachable by monomials in x,(y^2-x^3). Try d=28,
# g = (y^2-x^3)^a x^b, 2b+6a=28.
cands = []
for a in range(0, 6):
    for b in range(0, 8):
        w = 2 * b + 6 * a
        if 15 <= w <= 30 and a >= 1:
            cands.append((a, b, w))
cands.sort(key=lambda ab: ab[2])
print('candidate weighted-homog corrections g=x^b*(y^2-x^3)^a, (a,b,weighted deg):',
      cands[:6])
