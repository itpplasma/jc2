#!/usr/bin/env python3
"""Exact behavioral oracles for the new (4,6) cusp cutoff, not repo-state tests."""
import json
import sympy as sp

t, z, U, V = sp.symbols("t z U V")
A, B, c3, c4, c6, inv = sp.symbols("A B c3 c4 c6 inv")


def dd(poly):
    return sp.cancel((poly - poly.subs(t, z)) / (t - z))


def order(poly, variable):
    if poly == 0:
        return None
    return min(m[0] for m in sp.Poly(poly, variable).monoms())


def checked(condition, label):
    if not condition:
        raise AssertionError(label)


# The local partner equation Dp=0 is smooth in (U,V) when A!=0.
D4 = U**3 - 2*U*V
D5 = U**4 - 3*U**2*V + V**2
D6 = U**5 - 4*U**3*V + 3*U*V**2
Dp = U + A*(U**2-V) + B*D4
Dq = c3*(U**2-V) + c4*D4 + (3*A*c6/(2*B))*D5 + c6*D6
res = sp.Poly(sp.resultant(Dp, 2*B*Dq, V), U)
low = [res.nth(i) for i in (1, 2, 3)]
gb = sp.groebner(low + [inv*A*B*c6-1], inv, c3, c4, c6, A, B,
                 domain=sp.QQ)
checked(list(gb) == [1], "high cusp survives saturated partner resultant")

# Moving a finite cusp to zero must preserve the actual infinity stratum.
alpha, beta, p3, p4, q5, q6 = sp.symbols("alpha beta p3 p4 q5 q6")
rel = 2*p4*q5 - 3*p3*q6
transformed = (2*(p4*alpha**4)*(alpha**5*(q5+6*beta*q6))
               - 3*(alpha**3*(p3+4*beta*p4))*(q6*alpha**6))
checked(sp.expand(transformed-alpha**9*rel) == 0, "affine invariance")

# Infinity levels, independently by symmetric polynomial elimination.
a, b, d, v, f, g = sp.symbols("a b d v f g")
vinf = (U**3+a*U+b)/(2*U)
R = sp.factor(4*U*(D6+d*D4+v*(U**2-V)+f*U+g).subs(V, vinf))
stated = (-U**6-2*a*U**4+2*(v-b)*U**3
          +(3*a*a-4*a*d+4*f)*U**2
          +(6*a*b-2*a*v-4*b*d+4*g)*U+3*b*b-2*b*v)
checked(sp.expand(R-stated) == 0, "infinity divided-difference identity")
checked(sp.expand(R.subs(v, 3*b/2)).coeff(U, 3) == b,
        "infinity order ceiling")

cases = [
    ("sharp_special", t**2+t**3+t**4,
     t**4+2*t**5+sp.Rational(4, 3)*t**6, 0, 1, 6),
    ("generic_high_cusp", t**2+t**3+t**4,
     t**4+2*t**5+sp.Rational(7, 3)*t**6, -3, 1, 8),
    ("nonbirational_even", t**2+t**4,
     t**4+sp.Rational(4, 3)*t**6, 0, 2, None),
    ("order_three", t**3+t**4,
     t**2+sp.Rational(3, 2)*t**5+t**6, 0, 1, 2),
    ("order_four", t**4, t**2+t**3+t**6, 0, 1, 4),
]
records = []
for name, p, q, want_rel, want_degree, want_order in cases:
    defect = 2*p.coeff(t, 4)*q.coeff(t, 5)-3*p.coeff(t, 3)*q.coeff(t, 6)
    field_gcd = sp.gcd(sp.Poly(p-p.subs(t, z), z, domain=sp.QQ.frac_field(t)),
                       sp.Poly(q-q.subs(t, z), z, domain=sp.QQ.frac_field(t)))
    partner_resultant = sp.factor(sp.resultant(dd(p), dd(q), z))
    conductor = order(partner_resultant, t)
    finite_gcd = sp.Poly(sp.gcd(p, q), t).monic()
    checked(defect == want_rel, name+" infinity")
    checked(field_gcd.degree() == want_degree, name+" field degree")
    checked(conductor == want_order, name+" branch conductor")
    checked(finite_gcd.as_expr() == t**2, name+" another preimage of cusp")
    records.append({"case": name, "infinity_relation": str(defect),
                    "field_degree": field_gcd.degree(),
                    "local_conductor": conductor,
                    "partner_resultant": str(partner_resultant)})

print(json.dumps({"status": "PASS", "field": "QQ",
                  "high_cusp_saturation": [str(x) for x in gb],
                  "infinity_level_indices": [3, 5, 7, 9],
                  "controls": records}, indent=2))
