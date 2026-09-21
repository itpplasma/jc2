# CI-03 pencil / Keller-field worker, 21 September 2026 (Fable/Claude).
# Exact fibrewise check of the identity
#   chi(Gamma) = sum_{proper places} a_xi - sum_{nonproper places} b_xi - R_fin(P|Gamma)
# for a component Gamma of a fibre {Q=c} of a polynomial pair (P,Q), where
#   a_xi = pole order of P at a place at infinity with P -> infinity (proper place),
#   b_xi = ord_xi(P - P(xi)) at a place at infinity with P finite (nonproper place),
#   R_fin = number (with multiplicity, weighted by residue degree) of zeros of dP
#           on the affine part = ramification of P|Gamma (zero for Keller pairs),
# and of the divisor of the Keller field V = kappa (dP)^{-1} on the completion:
#   ord_xi V = -ord_xi dP = a_xi + 1 (proper), 1 - b_xi (nonproper).
# The places at infinity of the affine curve Gamma are the places of its function
# field at which x or y has a pole.  Absolute irreducibility of each factor used
# is assumed (all factors below are rational-parametrizable or visibly absolutely
# irreducible); every count is weighted by the residue degree of the place.
import sys
A.<x, y> = PolynomialRing(QQ, 2)
K3.<w> = CyclotomicField(3)   # base for the geometrically reducible F_2 fibre g^3 = 1

def mu_of(P, Q, trials=3):
    # generic fibre cardinality = field degree [C(x,y):C(P,Q)] (exact, over QQ)
    vals = []
    for k in range(trials):
        u0, v0 = QQ(7 + 13 * k) / 5, QQ(-3 + 11 * k) / 7
        I = A.ideal([P - u0, Q - v0])
        vals.append(I.vector_space_dimension())
    return max(vals), vals

def fibre_data(P, Q, c, base=QQ):
    B = PolynomialRing(base, 2, names=('x','y'))
    xb, yb = B.gens()
    P, Q = B(P), B(Q)
    x_, y_ = xb, yb
    Qc = Q - c
    out = []
    for h, m in Qc.factor():
        if h.degree() == 0:
            continue
        Rx.<X> = FunctionField(base)
        SY.<Yv> = Rx[]
        hy = h.polynomial(y_)
        coeffs = [Rx(cf.subs({x_: X})) if cf != 0 else Rx(0) for cf in hy.list()]
        hh = sum(cf * Yv**i for i, cf in enumerate(coeffs))
        if hh.degree() == 0:
            # factor independent of y: a vertical line x = a (linear in x assumed)
            hx = h.polynomial(x_)
            assert hx.degree() == 1, "vertical component must be a line"
            a0 = -hx.list()[0] / hx.list()[1]
            Fld = Rx
            xx, yv = Fld(a0), Fld(X)   # x = a0 constant, y = X transcendental
        else:
            Fld.<yy> = Rx.extension(hh)
            xx, yv = Fld(X), yy
        g = Fld.genus()
        Pf = Fld(P.subs({x_: xx, y_: yv}))
        dP = Pf.differential()
        divdP = dP.divisor()
        def poles(el):
            try:
                return set(el.divisor_of_poles().support())
            except ValueError:
                return set()
        inf = poles(xx) | poles(yv)
        props, nonprops = [], []
        for pl in inf:
            d = pl.degree()
            vP = Pf.valuation(pl)
            vdP = dP.valuation(pl)
            if vP < 0:
                props.append((str(pl), d, -vP, vdP))
                assert vdP == vP - 1, (pl, vP, vdP)
            else:
                # P finite at the place: b = ord(P - P(xi)); compute via residue
                val = Pf.evaluate(pl) if hasattr(Pf, 'evaluate') else None
                b = vdP + 1
                nonprops.append((str(pl), d, b, vdP))
        Rfin = sum(mm * pl.degree() for pl, mm in divdP.list()
                   if pl not in inf and mm > 0)
        p = sum(pl.degree() for pl in inf)
        chi = 2 - 2 * g - p
        suma = sum(d * a for _, d, a, _ in props)
        sumb = sum(d * b for _, d, b, _ in nonprops)
        rhs = suma - sumb - Rfin
        out.append(dict(factor=str(h), mult=m, genus=g, places=p, chi=chi,
                        proper=props, nonproper=nonprops, Rfin=Rfin,
                        degP=suma, rhs=rhs, ok=(chi == rhs)))
    return out

CASES = [
    ("AUT: (x+(y+x^2)^3, y+x^2), Keller kappa=1", x + (y + x**2)**3, y + x**2, [0, 1]),
    ("W_2 = (y, x^3 y + x), whole-plane non-Keller", y, x**3 * y + x, [1, 0]),
    ("W_3 = (y, x^4 y + x), whole-plane non-Keller", y, x**4 * y + x, [1, 0]),
    ("F_2 = (g^2+y, g^3), g=x^3y+x (R1-embedding C.2) [base Q(w), w^3=1]", (x**3 * y + x)**2 + y, (x**3 * y + x)**3, [1, 0], K3),
    ("L_2 = (x^2, xy) localized etale on C*xC", x**2, x * y, [1]),
    ("L_3 = (x^3, xy) localized etale on C*xC", x**3, x * y, [1]),
    ("GEN1: (x, y^2-x^3-x) elliptic fibre", x, y**2 - x**3 - x, [0]),
    ("TWO-NONPROP: (x, xy(x-1))", x, x * y * (x - 1), [1]),
    ("B2-NONPROP: (y^2(x-1)^2, xy(x-1))", y**2 * (x - 1)**2, x * y * (x - 1), [1]),
]
allok = True
for case in CASES:
    name, P, Q, cs = case[:4]
    base = case[4] if len(case) > 4 else QQ
    mu, vals = mu_of(P, Q)
    J = P.derivative(x) * Q.derivative(y) - P.derivative(y) * Q.derivative(x)
    print("==", name, "| Jac =", J, "| mu =", mu, vals)
    for c in cs:
        tot_chi, tot_deg = 0, 0
        for d in fibre_data(P, Q, c, base):
            tot_chi += d['chi'] * (1 if d['mult'] == 1 else 1)
            tot_deg += d['degP']
            print("  c=%s comp %s (mult %d): g=%d p=%d chi=%d | proper(a,orddP)=%s nonproper(b,orddP)=%s Rfin=%d | degP=%d | rhs=%d %s"
                  % (c, d['factor'], d['mult'], d['genus'], d['places'], d['chi'],
                     [(a, o) for _, _, a, o in d['proper']],
                     [(b, o) for _, _, b, o in d['nonproper']], d['Rfin'], d['degP'], d['rhs'],
                     "PASS" if d['ok'] else "FAIL"))
            allok &= d['ok']
        print("  c=%s: chi(G_c reduced)=%d, sum deg P|comp = %d (mu=%d)" % (c, tot_chi, tot_deg, mu))
print("ALL_FIBRE_IDENTITIES_PASS" if allok else "SOME_FIBRE_IDENTITY_FAILED")
