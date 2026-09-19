import sympy as sp
x,y,t,z = sp.symbols('x y t z')

def jac(P,Q,a=x,b=y):
    return sp.diff(P,a)*sp.diff(Q,b)-sp.diff(P,b)*sp.diff(Q,a)

# Fresh instance, not in check_global_prefix.py's globalization_models() grid
# ((2,3,2),(2,4,3),(4,5,2)): use u=2, v=5, r=2, face root at z=2 (not z=1).
u, v, r = 2, 5, 2
d = u//2
delta = 2*v-u
f = z-2
H = y**(v-d)*f.subs(z, x*x*y)
K = sp.expand(H + y**(v-d-1) + x*y)
P = sp.expand(K**r + K + x)

# 1. F must be a genuine polynomial in t (own independent check, own substitution route).
Fsub = P.subs({x: t*z, y: t**-2/z}, simultaneous=True)
F = sp.expand(t**(r*delta)*Fsub)
Fpoly = sp.Poly(F, t)
assert min(Fpoly.monoms())[0] >= 0, "F has negative t-powers"
print("F is a genuine polynomial in t of degree", Fpoly.degree())

# 2. Own independent recursion for d_j (same defining formula as note 01 eq (1),
#    reimplemented independently, not calling check_global_prefix.py).
C = z**(d-v)*f
out = [C]
for j in range(1, 2*delta):
    prior = sum(out[k]*t**k for k in range(j))
    Ej = sp.expand(F - prior**r).coeff(t, j)
    dj = sp.cancel(Ej/(r*C**(r-1)))
    out.append(dj)

a_lo, b_hi = d-v, u-v
bad = []
for j, dj in enumerate(out):
    dj = sp.together(dj)
    num, den = sp.fraction(dj)
    # Laurent-polynomiality: denominator must be a pure power of z (a unit times z^k), no (z-2) factor.
    den_f = sp.factor(den)
    if den_f != 1 and z-2 in sp.Mul.make_args(den_f):
        bad.append(j)
    if dj == 0:
        continue
    dj_expand = sp.expand(dj*z**30)  # clear negative powers for exponent scan
    poly = sp.Poly(dj_expand, z)
    exps = [m[0]-30 for m in poly.monoms()]
    lo, hi = min(exps), max(exps)
    pred_lo, pred_hi = a_lo+ -(-j//2), b_hi+ j//2   # ceil(j/2), floor(j/2)
    assert lo >= pred_lo and hi <= pred_hi, (j, lo, hi, pred_lo, pred_hi)

assert not bad, f"poles at z=2 in rows {bad}"
print(f"All d_j for j<2*delta={2*delta} are Laurent polynomials in z with the predicted support "
      "interval (independently recomputed, fresh face root z=2, fresh (u,v,r)=(2,5,2)).")

# 3. Build H_+ (through j=delta+1) and pull back to native (x,y); check explicit membership in C[x,y].
Hplus_tz = sum(out[j]*t**j for j in range(delta+2))
native_terms = []
for j in range(delta+2):
    dj = sp.expand(out[j])
    for term in sp.Add.make_args(dj):
        coeff, e = term.as_coeff_exponent(z) if term.free_symbols else (term, 0)
        ex = 2*e + delta - j
        ey = e + delta - j
        native_terms.append(coeff*x**ex*y**ey)
Hplus_native = sp.expand(sum(native_terms))
assert Hplus_native.is_polynomial(x, y)
print("H_+ is an explicit polynomial in C[x,y]:", Hplus_native.is_polynomial(x,y))
Hpoly = sp.Poly(Hplus_native, x, y)
degs = Hpoly.monoms()
assert all(0 <= i <= u and 0 <= k <= v for i,k in degs)
assert (u, v) in degs
d1_coeff = out[1]
print("d1 =", d1_coeff, " (expect 0)")
assert sp.expand(d1_coeff) == 0
print("PASS: fresh (u,v,r)=(2,5,2), face root z=2 instance confirms global Laurent-polynomiality, "
      "sharp support, and explicit polynomial membership of H_+ in C[x,y] with corner x^u y^v and d1=0.")
