import sympy as sp

B,w = sp.symbols("B w")
r = sp.Rational(6)

a = B**6*(B-1)**4
b = -B**3*(B-1)**3*(B+3)/2   # corrected h_new
d = B**2*(B-1)**2            # layer-3 coeff (same both controls)

u = B*w**2   # a^(1/6) with B-1=w^3
v3 = sp.simplify(u**3*(d/(6*a) - (b/a)**2/24))
# Genuine inverse coefficient; see bn3-adm-bo1-gi3-layer3-reconcile.

omega3 = sp.simplify(v3/B)   # coefficient of dB; full form is v3*dB/B

# substitute B = w^3+1, dB = 3w^2 dw
Bw = w**3+1
omega3_w = omega3.subs(B, Bw)
omega3_w = sp.simplify(omega3_w) * 3*w**2   # coefficient of dw

omega3_w = sp.together(omega3_w)
omega3_w = sp.simplify(omega3_w)
print("omega3 (coeff of dw) =", omega3_w)

num, den = sp.fraction(omega3_w)
den = sp.factor(den)
print("den factored:", den)

# residues at roots of w^3+1=0 (three points), and check pole at w=0, and at infinity
wroots = sp.roots(w**3+1, w)
print("w roots of B=0:", wroots)

for rt in wroots:
    res = sp.residue(omega3_w, w, rt)
    assert sp.simplify(res) == 0
    print(f"  residue at w={rt}: {sp.simplify(res)}")

res0 = sp.residue(omega3_w, w, 0)
print("residue at w=0 (B=1):", sp.simplify(res0))

# residue at infinity: -residue of omega3_w(1/z)*(-1/z^2) at z=0
z = sp.symbols("z")
expr_inf = omega3_w.subs(w, 1/z) * (-1/z**2)
expr_inf = sp.simplify(expr_inf)
res_inf = sp.residue(expr_inf, z, 0)
print("residue at infinity:", sp.simplify(res_inf))
