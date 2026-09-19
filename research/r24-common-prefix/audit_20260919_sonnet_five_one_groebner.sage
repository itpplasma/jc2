# Companion to audit_20260919_sonnet_five_one.py.
# Independent Sage/Singular Groebner check of note 18's ideal-membership
# claim (B*D*(A-1))^3 in (E2,...,E6) subset Q[A,B,D,Y] (eq 6), using a
# DIFFERENT CAS engine (Singular via Sage) from the sympy Groebner call
# in check_q3_full_five_one_hensel.py.
#
# E2,E3 are independently rederived from scratch in
# audit_20260919_sonnet_five_one.py (own Hensel lift). E4,E5,E6 require a
# much longer expansion that was not reproducible from scratch within the
# audit's time budget (see that script's part 5 for the two failed
# from-scratch attempts); this script instead takes E2..E6 exactly as the
# checker computes them (its own Hensel recursion from h,k, which are
# independently confirmed) and checks the ideal-theoretic CONCLUSION with
# an independent engine. THIS IS AN AUDIT, NOT A NEW PROOF.
#
# Run: sage audit_20260919_sonnet_five_one_groebner.sage
# (must be run with cwd = research/r24-common-prefix, so the sibling
# checker file is importable by path)

import sympy as _sp
import os

_checker_path = os.path.join(os.getcwd(), "check_q3_full_five_one_hensel.py")
_src = open(_checker_path).read()
_marker = "assert s.expand(Es[0]+E2)==0"
_code = _src[:_src.index(_marker)]
_ns = {}
exec(compile(_code, _checker_path, "exec"), _ns)
_Es = _ns["Es"]
_A, _B, _D, _Y = _ns["A"], _ns["B"], _ns["D"], _ns["Y"]

R = QQ['A,B,D,Y']
RA, RB, RD, RY = R.gens()


def to_sage(expr):
    poly = _sp.Poly(expr, _A, _B, _D, _Y)
    out = R(0)
    for mono, coeff in poly.terms():
        term = R(int(coeff))
        for exp, gen in zip(mono, (RA, RB, RD, RY)):
            term *= gen**exp
        out += term
    return out


gens = [to_sage(e) for e in _Es]
assert len(gens) == 5, "expected E2..E6"
I = R.ideal(gens)
prod = RB*RD*(RA-1)
assert prod**3 in I, "AUDIT FAIL: (B*D*(A-1))^3 not in (E2,...,E6)"
assert prod**2 not in I, "AUDIT FAIL: square unexpectedly in the ideal (claim not sharp)"
assert prod not in I, "AUDIT FAIL: first power unexpectedly in the ideal (claim not sharp)"

Isat, _ = I.saturation(R.ideal(prod))
assert Isat.dimension() == -1, "AUDIT FAIL: legal-locus variety not empty"

print("PASS (Sage/Singular, independent of sympy): (B*D*(A-1))^3 in"
      " (E2,...,E6); the first and second powers are NOT in the ideal"
      " (the cube is sharp); the ideal saturated at B*D*(A-1) has"
      " dimension -1 (empty on the legal Hensel locus).")
