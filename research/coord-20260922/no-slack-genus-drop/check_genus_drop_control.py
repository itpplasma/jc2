#!/usr/bin/env python3
"""Exact checks for the genus-drop control u = x^2 y^2 + 2 x y + x^3.

Claims checked (proof.md, Section 5):
  C1  u + 1 = (x y + 1)^2 + x^3.
  C2  the only affine critical point is (0,0), with value 0; the fibre u=-1
      is smooth (Groebner basis of (u+1, u_x, u_y) is {1}).
  C3  tau -> (-tau^2, (1 - tau^3)/tau^2) is a bijection C^* -> {u=-1}
      with inverse tau = -(x y + 1)/x; hence that fibre is C^*, irreducible,
      compact genus 0, two places at infinity.
  C4  for s = c+1 not in {0,1}, (x,y) -> (x, w=xy+1) is birational onto the
      smooth affine cubic w^2 = s - x^3 (discriminant -27 s^2), so g = 1.
  C5  independent oracle: Singular normal.lib genus() of the projective
      closure gives 1 at several generic c and 0 at c=-1.
  C6  scaling phi_l(x,w) = (l^2 x, l^3 w) maps E_s to E_{l^6 s} and pulls
      dx/w back to l^{-1} dx/w; hence the holomorphic period obeys
      Pi(l^6 s) = l^{-1} Pi(s) and the monodromy around s=0 (c=-1) acts on
      the holomorphic line by exp(-2 pi i/6) != 1: T_{-1} != I on Lbar.
"""
import shutil
import subprocess
import tempfile

import sympy as sp

x, y, t, s, l, w = sp.symbols("x y tau s lam w")
u = x**2 * y**2 + 2 * x * y + x**3
res = {}

# C1
res["C1"] = sp.expand(u + 1 - ((x * y + 1) ** 2 + x**3)) == 0

# C2
ux, uy = sp.diff(u, x), sp.diff(u, y)
crit = sp.solve([ux, uy], [x, y], dict=True)
G = sp.groebner([u + 1, ux, uy], x, y, order="lex")
res["C2"] = (crit == [{x: 0, y: 0}] and u.subs({x: 0, y: 0}) == 0
             and list(G.exprs) == [1])

# C3
xt, yt = -t**2, (1 - t**3) / t**2
on_fibre = sp.simplify(u.subs({x: xt, y: yt}) + 1) == 0
tau_back = sp.simplify(-(xt * yt + 1) / xt - t) == 0
# converse: with tau=-(xy+1)/x one has tau^2 + x = (u+1)/x^2 and
# (1 - tau^3) - y tau^2 = -(u+1)(xy+1)/x^3 ... check both identities
T = -(x * y + 1) / x
id1 = sp.simplify(T**2 + x - (u + 1) / x**2) == 0
rem = sp.together((1 - T**3) - y * T**2)
num = sp.numer(rem)
q, r = sp.div(sp.expand(num), sp.expand(u + 1), x, y)
id2 = (r == 0)
# x=0 is not on the fibre: u(0,y)+1 = 1
id3 = sp.expand(u.subs(x, 0) + 1) == 1
res["C3"] = on_fibre and tau_back and id1 and id2 and id3

# C4
disc = sp.discriminant(s - x**3, x)
bir = sp.expand((x * y + 1) ** 2 + x**3 - (u + 1)) == 0
res["C4"] = sp.simplify(disc + 27 * s**2) == 0 and bir

# C5 (independent oracle: Singular)
def singular_genus(cval):
    prog = ('LIB "normal.lib"; ring r=0,(x,y),dp; poly u=x2y2+2xy+x3;'
            f' print(genus(ideal(u-({cval})))); quit;')
    with tempfile.NamedTemporaryFile("w", suffix=".sing", delete=False) as f:
        f.write(prog)
        name = f.name
    out = subprocess.run(["Singular", "-q", name], capture_output=True,
                         text=True, timeout=300).stdout
    return int([ln for ln in out.splitlines() if ln.strip()][-1])

if shutil.which("Singular"):
    gens = {c: singular_genus(c) for c in ["17/3", "-5/7", "2", "-1"]}
    res["C5"] = (gens["-1"] == 0 and
                 all(gens[c] == 1 for c in ["17/3", "-5/7", "2"]))
    res["C5_values"] = gens
else:
    res["C5"] = None

# C6
xs, ws = l**2 * x, l**3 * w
scal = sp.expand(ws**2 + xs**3 - l**6 * (w**2 + x**3)) == 0
pull = sp.simplify(sp.diff(xs, x) / ws - (1 / l) / w) == 0
res["C6"] = scal and pull

for k, v in res.items():
    print(k, v)
ok = all(v for k, v in res.items() if not k.endswith("_values"))
print("ALL_PASS" if ok else "FAIL")
