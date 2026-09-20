#!/usr/bin/env python3
"""Numeric step 1: nodes and tangencies of xi -> (p(xi), q(xi))."""
import sympy as sp, numpy as np, itertools, json, sys
xi, et = sp.symbols('xi eta')
def analyse(p, q, name):
    r, s = sp.degree(p, xi), sp.degree(q, xi)
    d1 = sp.cancel((p - p.subs(xi, et)) / (xi - et)); d2 = sp.cancel((q - q.subs(xi, et)) / (xi - et))
    res = sp.Poly(sp.resultant(d1, d2, et), xi)
    coeffs = [complex(c) for c in res.all_coeffs()]
    rts = np.roots(coeffs)
    f1 = sp.lambdify((xi, et), d1, 'numpy'); f2 = sp.lambdify((xi, et), d2, 'numpy')
    fp = sp.lambdify(xi, p, 'numpy'); fq = sp.lambdify(xi, q, 'numpy')
    dp = sp.lambdify(xi, sp.diff(p, xi), 'numpy'); dq = sp.lambdify(xi, sp.diff(q, xi), 'numpy')
    nodes = []
    for a, b in itertools.combinations(rts, 2):
        if abs(a - b) < 1e-9: continue
        if abs(f1(a, b)) < 1e-7 and abs(f2(a, b)) < 1e-7:
            # Newton-refine the pair on the 2x2 system d1=d2=0
            for _ in range(30):
                F = np.array([f1(a, b), f2(a, b)]); h = 1e-7
                J = np.array([[(f1(a+h,b)-f1(a,b))/h, (f1(a,b+h)-f1(a,b))/h],[(f2(a+h,b)-f2(a,b))/h, (f2(a,b+h)-f2(a,b))/h]])
                try: da, db = np.linalg.solve(J, -F)
                except np.linalg.LinAlgError: break
                a, b = a + da, b + db
                if abs(da) + abs(db) < 1e-15: break
            if not any(abs(a - x) < 1e-8 and abs(b - y) < 1e-8 or abs(a - y) < 1e-8 and abs(b - x) < 1e-8 for x, y in nodes):
                nodes.append((a, b))
    tang = np.roots([complex(c) for c in sp.Poly(sp.diff(p, xi), xi).all_coeffs()])
    print(f"== {name}: p={p}, q={q}, (r,s)=({r},{s})  expected nodes {(r-1)*(s-1)//2}, found {len(nodes)}")
    print("  tangencies xi:", np.round(tang, 6), " P-values:", np.round(fp(tang), 6))
    crit = list(fp(tang))
    for a, b in nodes:
        det = dp(a)*dq(b) - dp(b)*dq(a)
        print(f"  node xi=({a:.6f}, {b:.6f})  P={fp(a):.6f} (check {abs(fp(a)-fp(b)):.1e}, {abs(fq(a)-fq(b)):.1e})  Q={fq(a):.6f}  tangent-det {abs(det):.3e}")
        crit.append(fp(a))
    mind = min(abs(u - v) for u, v in itertools.combinations(crit, 2))
    print(f"  {len(crit)} critical values, min separation {mind:.3e}")
    return dict(name=name, p=str(p), q=str(q), r=int(r), s=int(s), tang=[[t.real, t.imag] for t in tang],
                nodes=[[[a.real, a.imag], [b.real, b.imag]] for a, b in nodes], crit=[[c.real, c.imag] for c in crit])
out = [analyse(xi**3 - 3*xi, xi**4 + xi**2 + 2*xi, "(3,4)"), analyse(xi**3 - 3*xi, xi**5 + xi**3 + 2*xi**2 + xi, "(3,5)")]
json.dump(out, open('curves.json', 'w'), indent=1)
