#!/usr/bin/env python3
"""Independent Sonnet audit script for R27_Q3_FIRST_BAND_SUBMERSION_EXCLUSION
(notes 11-12: check_q3_separable_first_band.py, check_q3_r2_general_first_band.py).

This is an AUDIT, not a proof and not a replacement for the frozen checkers.
Method: instead of trusting the notes' resultant-elimination route, construct
an EXPLICIT critical point end to end for several random rational instances,
using each note's OWN formulas (11)/(6) for x_*, and re-verify P_x=P_y=0 by
direct symbolic substitution back into the ORIGINAL bivariate P(x,y) -- not
just the reduced (H,z) system. Deterministic (fixed rational instances), no
network access. Uses sympy exact algebra (including exact algebraic numbers
via CRootOf where a resultant root is irrational).
"""
import sympy as sp

H, z, x, y = sp.symbols('H z x y')
F = z**2*(z - 1)

print("=== Packet 12 (r=2 general first band): explicit critical points ===")


def packet12_instance(Hs, zs, Ds, label):
    """Pick H*, z*, D* (avoiding the illegal z in {0,1}, H=0, D=0), back-solve
    the note's own linear equations (5)-(6) for A, C given a fixed B, take g
    from the compatibility equation (7)/(8), and verify the final claim."""
    assert zs not in (0, 1) and Hs != 0 and Ds != 0
    Bs = sp.Rational(1, 3)
    A, C = sp.symbols('A C')
    c1_eq = sp.Eq(7*C*zs**2 + (3*A + 3*Bs*Hs - 6*C)*zs - 2*A - 2*Bs*Hs, 0)
    d_eq = sp.Eq(A - 3*Bs*Hs + C*zs, Ds)
    sol = sp.solve([c1_eq, d_eq], [A, C], dict=True)
    assert len(sol) == 1
    Aval, Cval = sp.nsimplify(sol[0][A]), sp.nsimplify(sol[0][C])
    if Aval + Cval == 0 or Cval == 0:
        print(label, "SKIP (degenerate/separable boundary, packet 11 territory)")
        return
    Fs = zs**2*(zs - 1)
    g4 = sp.nsimplify(Fs*Ds**4/(4096*Hs**9))
    gval = sp.root(g4, 4)
    assert sp.simplify(Fs*Ds**4 - 4096*Hs**9*gval**4) == 0
    xstar = sp.simplify(4*Hs*(2*gval*Hs)/Ds)  # note's formula (11)
    assert sp.simplify(xstar**4 - Fs/Hs) == 0
    ystar = sp.simplify(zs/xstar**2)
    xv, yv = sp.symbols('xv yv')
    zxy = xv**2*yv
    Hxy = yv**2*(zxy - 1)
    Pxy = gval*Hxy**2 + xv*(Aval + Bs*Hxy + Cval*zxy)
    valx = sp.simplify(sp.diff(Pxy, xv).subs({xv: xstar, yv: ystar}))
    valy = sp.simplify(sp.diff(Pxy, yv).subs({xv: xstar, yv: ystar}))
    print(label, "A=", Aval, "B=", Bs, "C=", Cval, "H*=", Hs, "z*=", zs,
          "Px*==0:", valx == 0, "Py*==0:", valy == 0)
    assert valx == 0 and valy == 0


packet12_instance(sp.Integer(1), sp.Integer(3), sp.Integer(2), "case-A-nonzero-1")
packet12_instance(sp.Rational(-2, 3), sp.Integer(5), sp.Integer(-1), "case-A-nonzero-2")
packet12_instance(sp.Integer(3), sp.Integer(-2), sp.Integer(4), "case-A-nonzero-3 (z*<0)")
packet12_instance(sp.Rational(1, 2), sp.Integer(7), sp.Integer(3), "case-A-nonzero-4")

print("=== Packet 11 (separable first band): explicit critical point ===")


def packet11_instance(Gpoly, apoly, fpoly, label):
    Gp = sp.diff(Gpoly, H); ap = sp.diff(apoly, H)
    A = sp.expand(apoly - 4*H*ap)
    C = sp.expand(fpoly*sp.diff(F, z) + 4*F*sp.diff(fpoly, z))
    assert sp.simplify(sp.diff(sp.expand(F*fpoly**4), z) - fpoly**3*C) == 0
    m, n = sp.degree(apoly, H), sp.degree(Gp, H)
    assert (4*m - (5 + 4*n)) % 4 != 0  # mod-4 degree separation (9)
    R = sp.expand(F*fpoly**4)
    Rpoly, Rp = sp.Poly(R, z), sp.Poly(sp.diff(R, z), z)
    g = sp.gcd(Rpoly, Rp)
    distinct = Rpoly.degree() - g.degree()
    assert distinct >= 2
    residual = Rp.exquo(g)
    assert residual.degree() == distinct - 1 and sp.gcd(residual, Rpoly).degree() == 0
    alpha = sp.nsimplify(residual.all_roots()[0])
    assert sp.simplify(F.subs(z, alpha)) != 0 and sp.simplify(fpoly.subs(z, alpha)) != 0
    Ealpha = sp.expand(F.subs(z, alpha)*fpoly.subs(z, alpha)**4*A**4 - 256*H**5*Gp**4)
    Hstar = sp.nsimplify(sp.Poly(Ealpha, H).all_roots()[0])
    assert sp.simplify(Hstar) != 0
    Aval, fval, Gpval = (sp.simplify(A.subs(H, Hstar)),
                         sp.simplify(fpoly.subs(z, alpha)),
                         sp.simplify(Gp.subs(H, Hstar)))
    if sp.simplify(Aval*fval) != 0:
        xstar = sp.simplify(4*Hstar*Gpval/(Aval*fval))
    else:
        assert sp.simplify(Gpval) == 0
        xstar = sp.root(sp.simplify(F.subs(z, alpha)/Hstar), 4)
    assert sp.simplify(xstar**4 - F.subs(z, alpha)/Hstar) == 0
    ystar = sp.simplify(alpha/xstar**2)
    xv, yv = sp.symbols('xv yv')
    zxy = xv**2*yv
    Hxy = yv**2*(zxy - 1)
    Pxy = Gpoly.subs(H, Hxy) + xv*apoly.subs(H, Hxy)*fpoly.subs(z, zxy)
    valx = sp.simplify(sp.diff(Pxy, xv).subs({xv: xstar, yv: ystar}))
    valy = sp.simplify(sp.diff(Pxy, yv).subs({xv: xstar, yv: ystar}))
    print(label, "alpha=", alpha, "H*=", Hstar, "Px*==0:", valx == 0, "Py*==0:", valy == 0)
    assert valx == 0 and valy == 0


packet11_instance(H**2 + 3*H, sp.Integer(2), z + 5, "sep-r2-a (deg a=0 edge case)")

print("=== legal-locus / illegal-division structural checks ===")
# C1 = (F' Phi + 4 F Phi_z)/z is an EXACT algebraic identity (division by z
# never at risk), independent of the specific linear Phi used in packet 12:
A_, B_, C_ = sp.symbols('A_ B_ C_')
Phi_gen = A_ + B_*H + C_*z
numerator = sp.expand(sp.diff(F, z)*Phi_gen + 4*F*sp.diff(Phi_gen, z))
assert sp.rem(numerator, z, z) == 0
print("division by z in C1 is an exact polynomial identity for any Phi: OK")
# E(H,z) at the illegal loci z=0,1 collapses to -4096 g^4 H^9, nonzero for
# H!=0, g!=0 -- so no admissible root of C1,E can land on the illegal locus.
g_, D_ = sp.symbols('g_ D_')
E_gen = z**2*(z-1)*D_**4 - 4096*g_**4*H**9
assert sp.simplify(E_gen.subs(z, 0) + 4096*g_**4*H**9) == 0
assert sp.simplify(E_gen.subs(z, 1) + 4096*g_**4*H**9) == 0
print("E(H,0)=E(H,1)=-4096 g^4 H^9 (nonzero off H=0,g=0): OK")

print("ALL AUDIT CHECKS PASSED")
