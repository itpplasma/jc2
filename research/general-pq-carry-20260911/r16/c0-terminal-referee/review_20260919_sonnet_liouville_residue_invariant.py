"""Independent re-derivation of checkpoint-13 Part 2 (R17_LIOUVILLE_RESIDUE_
INVARIANT): the residue formula Res(x dy)=-B[tau^(B-A)]X(tau) on a branch
x=tau^A X(tau), y=tau^(-B), and the automorphism-invariance claim
Res(X dY)=delta*Res(x dy) for a polynomial source automorphism with
J(Phi)=delta. Computed directly from the definitions, not by algebraic
manipulation of the note's own displayed equations."""
import sympy as sp

tau, alp = sp.symbols('tau alpha')


def res_x_dy(A, B, Xcoeffs):
    """x=tau^A*X(tau), y=tau^-B, X(tau)=sum Xcoeffs[k]*tau^k. Returns Res(x dy)."""
    X = sum(c * tau**k for k, c in enumerate(Xcoeffs))
    x = tau**A * X
    y = tau**(-B)
    dydtau = sp.diff(y, tau)
    integrand = sp.expand(x * dydtau)  # x dy/dtau ; residue = coeff of tau^-1
    return residue_of_series(integrand)


def residue_of_series(expr):
    expr = sp.expand(expr)
    # expr is a Laurent polynomial in tau; extract coeff of tau^-1 termwise
    poly_terms = expr.as_ordered_terms()
    total = 0
    for term in poly_terms:
        c, e = term.as_coeff_exponent(tau)
        if e == -1:
            total += c
    return sp.simplify(total)


print("=== Part A: Res(x dy) = -B [tau^(B-A)] X(tau), several (A,B) ===")
cases = [
    (1, 1, [3, 5, 7]),      # A=B=1: predicts -1*X(0)=-3
    (2, 1, [3, 5, 7]),      # A>B: predicts 0 (negative index coeff)
    (1, 3, [3, 5, 7, 11]),  # A<B: predicts -3*[tau^2]X = -3*7 = -21
    (2, 5, [2, 0, 0, 9, 4, 6, 1]),  # A<B, several coeffs
]
for A, B, Xc in cases:
    direct = res_x_dy(A, B, Xc)
    idx = B - A
    predicted = -B * (Xc[idx] if 0 <= idx < len(Xc) else 0)
    print(f"A={A} B={B}: direct Res={direct}, formula predicts {predicted}, match={direct==predicted}")
    assert direct == predicted

print("\n=== Part B: automorphism invariance Res(X dY) = delta * Res(x dy) ===")
x_, y_ = sp.symbols('x_ y_')


def apply_and_residue(Xmap, Ymap, A, B, Xcoeffs):
    """Xmap,Ymap: sympy exprs in x_,y_. Branch x=tau^A*X(tau), y=tau^-B."""
    Xser = sum(c * tau**k for k, c in enumerate(Xcoeffs))
    xb = tau**A * Xser
    yb = tau**(-B)
    Xb = Xmap.subs({x_: xb, y_: yb})
    Yb = Ymap.subs({x_: xb, y_: yb})
    dYdtau = sp.diff(Yb, tau)
    integrand = sp.expand(Xb * dYdtau)
    return residue_of_series(integrand)


autos = [
    ("shear (x+y^2,y)", x_ + y_**2, y_, 1),
    ("shear (x,y+x^3)", x_, y_ + x_**3, 1),
    ("scaling (2x,3y)", 2*x_, 3*y_, 6),
    ("composed shear+scale (2x+y^2, 3y)", 2*x_ + y_**2, 3*y_, 6),
]
for name, Xmap, Ymap, delta in autos:
    Jdelta = sp.simplify(sp.diff(Xmap, x_) * sp.diff(Ymap, y_) - sp.diff(Xmap, y_) * sp.diff(Ymap, x_))
    assert Jdelta == delta, f"{name}: Jacobian mismatch {Jdelta} vs claimed {delta}"
    for A, B, Xc in [(1, 1, [3, 5, 7]), (2, 1, [3, 5, 7]), (1, 3, [3, 5, 7, 11])]:
        base = res_x_dy(A, B, Xc)
        mapped = apply_and_residue(Xmap, Ymap, A, B, Xc)
        pred = delta * base
        ok = sp.simplify(mapped - pred) == 0
        print(f"{name}: A={A} B={B}: Res(xdy)={base}, Res(XdY)={mapped}, "
              f"delta*Res(xdy)={pred}, match={ok}")
        assert ok

print("\n=== Part C: elementary check that d(anything Laurent) has zero residue ===")
# Sanity: the mechanism behind (2) is d(S)=X dY-delta x dy for some polynomial S;
# an exact differential of ANY Laurent series in tau has residue 0. Confirm directly.
for expr in [tau**3 + 5*tau**-2 + 7, alp*tau**5 - 3*tau**-7, tau**0]:
    dexpr = sp.diff(expr, tau)
    assert residue_of_series(sp.expand(dexpr)) == 0
print("PASS: d(Laurent series) always has residue 0, for several test series including "
      "negative-power terms (the elementary fact underlying (2) and the slope-one "
      "contradiction alike).")

print("\nPASS: Res(x dy)=-B[tau^(B-A)]X(tau) confirmed on 4 branches by direct "
      "differentiation+residue extraction (not the note's own displayed algebra); "
      "Res(X dY)=delta*Res(x dy) confirmed on 4 distinct explicit polynomial source "
      "automorphisms (2 elementary shears, 1 scaling, 1 composition) crossed with 3 "
      "branches, all by literally substituting X(x(tau),y(tau)),Y(x(tau),y(tau)) and "
      "extracting the residue of the resulting Laurent series, independent of the "
      "note's own 'XdY-delta xdy=dS is exact' argument.")
