import sympy as sp

x,y,B,t = sp.symbols("x y B t")

def Pexpr(delta=False):
    S = x*(1-B) + (x**2*y)**3*(B-1)**2
    P = S**2 - y
    if delta:
        P = P + sp.Rational(3,2)*x**4*y*(B-1)**4
    return P

for label, P in [("original", Pexpr(False)), ("corrected", Pexpr(True))]:
    Pxt = P.subs({x: B/t**2, y: t**3/B})
    Pxt = sp.together(sp.expand(Pxt))
    num, den = sp.fraction(Pxt)
    num = sp.expand(num); den = sp.expand(den)
    # den should be a monomial in t,B
    polyN = sp.Poly(num, t)
    denPoly = sp.Poly(den, t)
    assert len(denPoly.terms())==1
    (dexp,), dcoef = denPoly.terms()[0]
    coeffs = {}
    for (texp,), c in polyN.terms():
        k = texp - dexp[0] if isinstance(dexp, tuple) else texp - dexp
        coeffs[k] = sp.simplify(sp.expand(c/dcoef))
    a = sp.factor(coeffs.get(-6,0))
    b = sp.factor(coeffs.get(-5,0))
    c3 = sp.factor(coeffs.get(-4,0))
    print(label, "keys:", sorted(coeffs.keys())[:6])
    print(" a=", a)
    print(" b=", b)
    print(" c(layer3)=", c3)
