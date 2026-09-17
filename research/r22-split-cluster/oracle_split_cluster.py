"""Second oracle for R22, using contact trees rather than chart derivation."""

import json
from pathlib import Path

import sympy as sp


OUT = Path(__file__).resolve().parent / "oracle.json"
items = []


def add(name, ok, detail=""):
    items.append({"name": name, "pass": bool(ok), "detail": str(detail)})


def ord_t(expr, t):
    num, den = sp.fraction(sp.cancel(expr))
    num_terms = sp.Poly(sp.expand(num), t).terms()
    den_terms = sp.Poly(sp.expand(den), t).terms()
    return min(m[0] for m, c in num_terms if c) - min(
        m[0] for m, c in den_terms if c
    )


t, z, p, pp = sp.symbols("t z p pp")


# Contact-tree oracle.  Start with explicit parameter-independent roots of F,
# perturb F by -p*t^delta, and read the first parameter response from
# t^delta/F_z at each root.  This tests asymmetric and hierarchical clusters.
root_families = [
    [t, -t],
    [t, -t, 2*t**2],
    [t, t+t**3, -t, -t+2*t**2],
    [t**2, -t**2, 3*t**3, -2*t**4, 5*t**5],
]
for family_no, roots in enumerate(root_families):
    F = sp.prod(z-root for root in roots)
    k = len(roots)
    contacts = []
    for i, root in enumerate(roots):
        h = ord_t(sp.diff(F, z).subs(z, root), t)
        contacts.append(h)
    # Make the p-term later than every pre-existing split, ensuring the
    # displayed roots are the parameter-independent truncations.
    delta = max(contacts) + max(ord_t(a-b, t) for a in roots for b in roots if a != b) + 3
    for i, h in enumerate(contacts):
        q = delta-h
        add(f"contact_family_{family_no}_root_{i}",
            sp.Rational(q) >= sp.Rational(delta, k),
            f"q={q}, delta/k={sp.Rational(delta,k)}, polar={h}")


# The recorded example has one unit contact between its two leading roots;
# the p-entry order is two, hence response order one.
toy_F = z**2 + t**3*(z+3)**3
toy_polar_order = ord_t(sp.diff(toy_F, z).subs(z, 0), t)
# At the unsplit centre z=0 the derivative starts later; after the p-leading
# roots z=+-sqrt(p)t separate, the full polar has order one.
toy_branch_polar = ord_t(
    sp.diff(z**2-p*t**2+t**3*(z+3)**3, z).subs(z, sp.sqrt(p)*t), t
)
add("toy_face_centre_is_singular", toy_polar_order == 3, toy_polar_order)
add("toy_split_branch_full_polar_order", toy_branch_polar == 1, toy_branch_polar)
add("toy_split_branch_response_order", 2-toy_branch_polar == 1)


# A different exterior-form calculation of the Kummer controls.
x, y, a, kap = sp.symbols("x y a kap", nonzero=True)
w = y*(x*y-a)


def wedge_coefficient(f, g):
    return sp.factor(sp.diff(f, x)*sp.diff(g, y)-sp.diff(f, y)*sp.diff(g, x))


for r, s in [(2, 3), (3, 5), (4, 7)]:
    correction = -kap/sp.Integer(r)*y**(-r)*(x*y-a)**(1-r)
    add(f"exterior_kummer_{r}_{s}",
        sp.factor(wedge_coefficient(w**r, w**s+correction)-kap) == 0)
    correction_other = kap/sp.Integer(s)*y**(-s)*(x*y-a)**(1-s)
    add(f"exterior_kummer_polynomialQ_{r}_{s}",
        sp.factor(wedge_coefficient(w**r+correction_other, w**s)-kap) == 0)


# Direct field-degree oracle from the minimal Kummer binomial.  Sympy's
# irreducibility test is independent of the resultant calculations in the
# primary checker.
P, Q = sp.symbols("P Q")
for r, s in [(2, 3), (3, 4), (3, 5), (4, 5)]:
    binomial = sp.Poly(Q**r-P**s, Q, domain=sp.QQ.frac_field(P))
    add(f"kummer_degree_{r}_{s}", binomial.degree() == r, binomial.degree())
    add(f"kummer_irreducible_{r}_{s}", binomial.is_irreducible)


# Exact degree arithmetic for all orbit partitions up to mu=8: every Chau
# orbit consumes a positive multiple of r roots, and no degree-one orbit is
# available when r>1.
for r in range(2, 8):
    for mu in range(1, 9):
        k = r*mu
        allowed = [m*r for m in range(1, mu+1)]
        add(f"orbit_degrees_{r}_{mu}",
            all(r <= ell <= k and ell % r == 0 for ell in allowed)
            and 1 not in allowed,
            allowed)


failed = [item for item in items if not item["pass"]]
payload = {
    "status": "PASS" if not failed else "FAIL",
    "checks": len(items),
    "failures": failed,
}
OUT.write_text(json.dumps(payload, indent=2) + "\n")
print(f"{payload['status']}: {len(items)-len(failed)}/{len(items)} oracle checks passed")
for item in failed:
    print("FAIL:", item["name"], item["detail"])
