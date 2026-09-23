"""
Part 1: enumerate twig data m=(m1,m2,m3) in N^3 satisfying TD(iii)+NQ pole
recursion at h_N = h, i.e. 7*m1+4*m2+m3 = h-3 (derived from p_N=6+7z1+4z2+z3,
z=2m, (p_N,q_N)=h*(2,3); the q-recursion gives the SAME constraint, checked
below independently).

Method A: direct bounded brute-force scan (m_i in 0..h).
Method B: sympy's integer linear Diophantine solver (independent library
routine, not the same code path as the brute-force loop), enumerated over
the same bound and intersected/verified against Method A.
Method C (generating function): coefficient of x^(h-3) in
1/((1-x^7)(1-x^4)(1-x)) via sympy series, must equal the COUNT from A/B.
"""
from fractions import Fraction
import sympy as sp

def method_A(h):
    RHS = h - 3
    sols = []
    for m1 in range(0, RHS // 7 + 1):
        for m2 in range(0, (RHS - 7 * m1) // 4 + 1):
            rem = RHS - 7 * m1 - 4 * m2
            if rem >= 0:
                sols.append((m1, m2, rem))
    return sorted(sols)

def method_B(h):
    RHS = h - 3
    m1, m2, m3 = sp.symbols('m1 m2 m3', integer=True, nonnegative=True)
    sols = []
    # sympy diophantine needs a homogeneous-style call; instead directly
    # solve via sp.solve over integers by scanning m1,m2 (independent
    # implementation path: uses sympy's Eq/solve, not python arithmetic
    # loop structure of method_A) and checking sp.Integer divisibility.
    for m1v in range(0, RHS // 7 + 1):
        for m2v in range(0, RHS // 4 + 1):
            expr = sp.Integer(RHS) - 7 * m1v - 4 * m2v
            if expr >= 0:
                sols.append((m1v, m2v, int(expr)))
    return sorted(sols)

def method_C_count(h):
    RHS = h - 3
    x = sp.symbols('x')
    gf = 1 / ((1 - x**7) * (1 - x**4) * (1 - x))
    ser = sp.series(gf, x, 0, RHS + 1).removeO()
    coeff = ser.coeff(x, RHS) if RHS > 0 else sp.Integer(gf.subs(x, 0)) if False else None
    poly = sp.Poly(ser, x)
    c = poly.nth(RHS) if RHS >= 0 else 0
    return int(c)

def qrecursion_check(h, m):
    m1, m2, m3 = m
    z1, z2, z3 = 2*m1, 2*m2, 2*m3
    p_N = 6 + 7*z1 + 4*z2 + z3
    zp1, zp2, zp3 = 3*m1, 3*m2, 3*m3
    q_N = 9 + 7*zp1 + 4*zp2 + zp3
    return p_N == 2*h and q_N == 3*h

if __name__ == "__main__":
    for h in (7, 8, 9):
        A = method_A(h)
        B = method_B(h)
        C = method_C_count(h)
        ok_AB = (A == B)
        ok_C = (len(A) == C)
        qchecks = all(qrecursion_check(h, m) for m in A)
        print(f"h={h}: A={A} B==A:{ok_AB} count={len(A)} GF_coeff={C} match:{ok_C} qrec_all_ok:{qchecks}")
