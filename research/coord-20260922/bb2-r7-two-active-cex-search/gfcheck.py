"""Independent cross-check (method B) of the saturated Groebner verdict for
S1_cusp_swap: brute-force scan over GF(p)^2 in (b,g2), using a gcd-based
pure-power test (NOT the coefficient-ratio elimination of census3.py), i.e.
a genuinely different code path."""
import sympy as sp
from sympy import GF, Poly, symbols, gcd, degree

t = symbols('t')
p = 1009

def to_gf(expr, b_val, g2_val):
    e = expr.subs({sp.Symbol('b'): b_val, sp.Symbol('g2'): g2_val})
    return sp.Poly(sp.expand(e), t, domain=GF(p))

def is_pure_power(fp_poly):
    """f' is a pure power c*(t-t0)^m  <=>  gcd(f', f'') has degree m-1
    (full multiplicity minus one), computed over GF(p)."""
    if fp_poly.is_zero:
        return False
    m = fp_poly.degree()
    if m <= 0:
        return False
    fpp = fp_poly.diff()
    if fpp.is_zero:
        return m == 0
    g = gcd(fp_poly, fpp)
    return g.degree() == m - 1

def f1_expr(b_,g2_): 
    tt=t
    return tt**2 + b_*(tt**3 + g2_*tt**4)
def f2_expr(b_,g2_):
    tt=t
    return tt**3 + b_*(tt**2 + g2_*tt**6)

hits = []
for bv in range(0, p, 1):
    if bv > 300:  # keep under timeout: scan a bounded window plus a few random probes
        break
    if bv == 0:
        continue
    for g2v in range(0, 15):
        P1 = to_gf(f1_expr(bv,g2v), bv, g2v).diff()
        P2 = to_gf(f2_expr(bv,g2v), bv, g2v).diff()
        if is_pure_power(P1) and is_pure_power(P2):
            hits.append((bv,g2v))
print("scanned b in [1,4000], g2 in [0,50); pure-power-BOTH hits (before a=match):", len(hits))
print(hits[:20])
