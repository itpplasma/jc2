#!/usr/bin/env python3
"""Step 1: explicit nodal rational curves of Chau type (r,s), r=3.
Curve: xi -> (p(xi), q(xi)), deg p = r = 3, deg q = s. Nodes: pairs xi != xi'
with p(xi)=p(xi'), q(xi)=q(xi'). Vertical tangencies: p'(xi)=0. Checks:
number of nodes = (r-1)(s-1)/2 - delta_O with delta_O the delta-invariant of
the branch at infinity ((eta^(s-r), eta^s): delta_O = (s-r-1)(s-1)/2 when
gcd(s-r,s)=1), all singularities nodes (distinct tangents), critical values
distinct."""
import sympy as sp
xi, et = sp.symbols('xi eta')
def analyse(p, q, name):
    r, s = sp.degree(p, xi), sp.degree(q, xi)
    print(f"== {name}: p={p}, q={q}, (r,s)=({r},{s})")
    # tangency parameters and values
    tang = sp.Poly(sp.diff(p, xi), xi).all_roots()
    tang = [sp.nsimplify(t) if t.is_rational else t for t in tang]
    tvals = [sp.simplify(p.subs(xi, t)) for t in tang]
    print("  tangency params:", [sp.N(t, 8) for t in tang], " P-values:", [sp.N(v, 8) for v in tvals])
    # nodes: eliminate. Let d1=(p(xi)-p(eta))/(xi-eta), d2=(q(xi)-q(eta))/(xi-eta)
    d1 = sp.cancel((p - p.subs(xi, et)) / (xi - et)); d2 = sp.cancel((q - q.subs(xi, et)) / (xi - et))
    res = sp.Poly(sp.resultant(d1, d2, et), xi)
    roots = res.all_roots()  # each node appears twice (xi and xi')
    nodes = []
    for a in roots:
        for b in roots:
            if a == b: continue
            if abs(complex(sp.N(d1.subs({xi: a, et: b}), 30))) < 1e-12 and abs(complex(sp.N(d2.subs({xi: a, et: b}), 30))) < 1e-12:
                pair = tuple(sorted([a, b], key=lambda z: (sp.re(sp.N(z, 30)), sp.im(sp.N(z, 30)))))
                if pair not in nodes: nodes.append(pair)
    delta_O = (s - r - 1) * (s - 1) // 2 if sp.gcd(s - r, s) == 1 else None
    print(f"  nodes found: {len(nodes)}  expected affine delta = {(r-1)*(s-1)//2} (total {(s-1)*(s-2)//2}, delta_O={delta_O})")
    nvals = []
    for a, b in nodes:
        pa, pb = sp.N(p.subs(xi, a), 15), sp.N(p.subs(xi, b), 15)
        # distinct tangents: (p'(a),q'(a)) not proportional to (p'(b),q'(b))
        det = sp.N(sp.diff(p, xi).subs(xi, a) * sp.diff(q, xi).subs(xi, b) - sp.diff(p, xi).subs(xi, b) * sp.diff(q, xi).subs(xi, a), 15)
        nvals.append(pa)
        print(f"    node params ({sp.N(a,8)}, {sp.N(b,8)})  P-value {pa}  tangent-det {abs(det):.3e}")
    allv = [complex(sp.N(v, 15)) for v in tvals] + [complex(v) for v in nvals]
    mind = min(abs(u - v) for i, u in enumerate(allv) for v in allv[i+1:])
    print(f"  critical values (tangencies + nodes): {len(allv)}, min pairwise distance {mind:.3e}")
    return {'p': p, 'q': q, 'tang': tang, 'tvals': tvals, 'nodes': nodes}
C34 = analyse(xi**3 - 3*xi, xi**4 + xi**2 + 2*xi, "(3,4)")
C35 = analyse(xi**3 - 3*xi, xi**5 + xi**3 + 2*xi**2 + xi, "(3,5)")
