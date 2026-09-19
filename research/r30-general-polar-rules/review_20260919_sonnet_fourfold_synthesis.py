#!/usr/bin/env python3
"""Independent cross-model verification for R30_Q3_FOURFOLD_ALLOCATION_SYNTHESIS.

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

CELL A. Reuses the shared packet-13 DEFINITIONS (Psi, F=dPsi/du, G=4Psi-s
dPsi/ds, and the global-to-local coefficient substitution) from
local_polar.py / check_uniform_fourfold_audit.py -- these encode the
identity being tested, not the verification method -- but replaces the
checkers' Singular local-standard-basis + vdim computation with an
INDEPENDENT algorithm: the local intersection multiplicity I_alpha(F,G) at
(s,v)=(0,0) is recomputed as the s-adic order of the resultant Res_v(F,G),
after first checking (by gcd of F(0,v),G(0,v)) that v=0 is the ONLY common
root at s=0, so no contamination from other roots of A0 affects the count.

CELL B. Independently recomputes U = Res_A(G67,G68), the first of the split-
simple closure's three projection polynomials (claimed degree 546, T-adic
valuation 32), using a DIFFERENT tool and algorithm than the checker: the
checker reconstructs U in sympy via Newton forward interpolation over many
integer T-evaluations of an sympy/ZZ resultant; here Singular computes the
SAME bivariate resultant directly via its own kernel resultant routine (no
interpolation), and the T-valuation is extracted by Singular's own repeated
exact division by T, entirely independent of sympy's gcd/interpolation code
path used in the checker.
"""
from __future__ import annotations
import importlib.util
import re as _re
import subprocess
import tempfile
from pathlib import Path
import sympy as sp

R29 = Path("research/r29-local-repeated-root-polar")
R30 = Path("research/r30-general-polar-rules")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


local_polar = load(R29 / "local_polar.py", "local_polar")
# check_uniform_fourfold_audit.py runs asserts at import time (it IS the
# checker); instead re-declare its global_substitution here verbatim from
# its own source so importing it doesn't re-trigger its own checker run.
src = (R29 / "check_uniform_fourfold_audit.py").read_text()
m = _re.search(r"def global_substitution.*?\n\n\n", src, _re.S)
ns = {"sp": sp, "local_polar": local_polar}
exec(m.group(0), ns)
global_substitution = ns["global_substitution"]

u, v, s = sp.symbols("u v s")


def resultant_order(F, G, root, label, expected):
    Fv = sp.expand(F.subs(u, v + root))
    Gv = sp.expand(G.subs(u, v + root))
    F0 = sp.Poly(Fv.subs(s, 0), v)
    G0 = sp.Poly(Gv.subs(s, 0), v)
    g = sp.Poly(sp.gcd(F0, G0), v)
    roots = sp.roots(g) if g.degree() > 0 else {}
    only_zero = (set(roots.keys()) == {sp.Integer(0)}) if roots else True
    print(f"[{label}] common roots of F(0,v),G(0,v) at s=0:", roots if roots else "(none)")
    assert only_zero, f"[{label}] contamination from another common root"
    R = sp.expand(sp.resultant(Fv, Gv, v))
    Rp = sp.Poly(R, s)
    assert not Rp.is_zero, f"[{label}] resultant identically zero"
    order = 0
    for c in Rp.all_coeffs()[::-1]:
        if sp.nsimplify(c) == 0:
            order += 1
        else:
            break
    print(f"[{label}] Res_v(F,G) s-order = {order} (expected {expected})")
    assert order == expected, f"[{label}] MISMATCH got {order} expected {expected}"


print("=" * 70)
print("CELL A: local intersection multiplicities via resultant s-order")
print("=" * 70)

A0_7, sub_7 = global_substitution(0, 0, 1, 1, 0, 0, 0, 1)
F7, G7 = local_polar.polars(A0_7)
F7, G7 = sp.expand(F7.subs(sub_7)), sp.expand(G7.subs(sub_7))
resultant_order(F7, G7, 0, "witness I=7", 7)

A0_9, sub_9 = global_substitution(1, 0, 1, 1, 0, 0, 0, 0)
F9, G9 = local_polar.polars(A0_9)
F9, G9 = sp.expand(F9.subs(sub_9)), sp.expand(G9.subs(sub_9))
resultant_order(F9, G9, 1, "witness I=9", 9)

print()
print("CELL A RESULT: both C0=0 witnesses (I=7, I=9) reproduced by an")
print("independent resultant-order computation, distinct from the")
print("checkers' Singular local vdim path.")

print()
print("=" * 70)
print("CELL B: split-simple closure U=Res_A(G67,G68) via Singular kernel")
print("resultant (independent of the checker's sympy interpolation)")
print("=" * 70)

split_simple = load(R30 / "check_four_two_split_simple_closure.py", "split_simple")
A, T = split_simple.A, split_simple.T
G67, G68 = split_simple.G67, split_simple.G68
p67 = sp.Poly(sp.expand(G67), A, T, domain=sp.QQ)
p68 = sp.Poly(sp.expand(G68), A, T, domain=sp.QQ)
print("G67 degrees (A,T):", p67.degree(A), p67.degree(T), "terms:", len(p67.terms()))
print("G68 degrees (A,T):", p68.degree(A), p68.degree(T), "terms:", len(p68.terms()))


def to_singular(expr):
    return str(sp.expand(expr)).replace("**", "^")


sing_script = f"""ring r=0,(A,T),dp;
poly f={to_singular(G67)};
poly g={to_singular(G68)};
poly myres=resultant(f,g,A);
int d=deg(myres);
poly h=myres;
int val=0;
while (subst(h,T,0)==0) {{ h=h/T; val=val+1; }}
"DEGREE:",d;
"VALUATION:",val;
quit;
"""
with tempfile.NamedTemporaryFile("w", suffix=".sing", delete=False) as fh:
    fh.write(sing_script)
    sing_path = fh.name
out = subprocess.run(["Singular", "-q", sing_path], capture_output=True,
                     text=True, timeout=280)
Path(sing_path).unlink(missing_ok=True)
if out.returncode != 0:
    raise RuntimeError(f"Singular failed: {out.stderr[-2000:]}")
deg_line = [l for l in out.stdout.splitlines() if "DEGREE" in l][0]
val_line = [l for l in out.stdout.splitlines() if "VALUATION" in l][0]
degree = int(_re.search(r"(\d+)\s*$", deg_line).group(1))
val = int(_re.search(r"(\d+)\s*$", val_line).group(1))
print(f"Singular Res_A(G67,G68): degree in T = {degree}, T-valuation = {val}")
assert degree == 546, f"degree mismatch: {degree}"
assert val == 32, f"valuation mismatch: {val}"
print()
print("CELL B RESULT: Singular's own kernel resultant + exact division loop")
print("independently reproduces U's claimed (degree, T-valuation) = (546, 32),")
print("without using the checker's sympy Newton-interpolation reconstruction.")
