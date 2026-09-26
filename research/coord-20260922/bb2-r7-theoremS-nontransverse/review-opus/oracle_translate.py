# Reviewer oracle 1 (sympy, exact): T*.2 line (0.1) under a full 2D translation w=(w1,w2),
# for non-node positions (tangency, D through C's cusp), plus the equal-slope control.
import sympy as sp, random
t, x, y, w1, w2 = sp.symbols('t x y w1 w2')
FC = y**2 - x**3                     # C: A_2 cusp, monic in y, sigma = 3/2
cases = {
 'tangent (2,5) at (1,1)': (t**2 + 2*t + 1, t**5 + 3*t + 1),   # D(0)=(1,1), D'(0)=(2,3) || tangent of C
 'through cusp (2,5)':     (t**2 - 1, t**5 - 1),               # D(1)=(0,0), C's cusp
 'CONTROL equal slope (2,3)': (t**2, t**3 + 1),
}
random.seed(7)
for name, (p, q) in cases.items():
    h = sp.expand(FC.subs({x: p + w1, y: q + w2}, simultaneous=True))
    P = sp.Poly(h, t)
    print(name, '| deg_t h_w =', P.degree(), '| lc =', sp.factor(P.LC()))
    h0 = sp.Poly(h.subs({w1: 0, w2: 0}), t)
    print('   w=0: deg', h0.degree(), 'squarefree', sp.gcd(h0, h0.diff(t)).degree() == 0,
          'factor', sp.factor_list(h0.as_expr())[1][:3])
    for k in range(3):
        a, b = sp.Rational(random.randint(-9, 9), 97), sp.Rational(random.randint(-9, 9), 89)
        hw = sp.Poly(h.subs({w1: a, w2: b}), t)
        sqf = sp.gcd(hw, hw.diff(t)).degree() == 0
        # no root at C's cusp: resultant of p+a and q+b with h (cusp at (0,0) of C)
        cusp_hit = sp.gcd(sp.Poly(p + a, t), sp.Poly(q + b, t)).degree() > 0
        # D_w self-node on C: two distinct roots with equal image; test numerically
        roots = sp.Poly(hw, t).nroots(n=30)
        pts = [(complex(p.subs(t, r) + a), complex(q.subs(t, r) + b)) for r in roots]
        mind = min((abs(u[0]-v[0]) + abs(u[1]-v[1]) for i, u in enumerate(pts) for v in pts[i+1:]), default=9)
        dmin = min(abs(complex(sp.diff(p, t).subs(t, r))) + abs(complex(sp.diff(q, t).subs(t, r))) for r in roots)
        print('   w=(%s,%s): deg %d squarefree %s cusp_hit %s min point sep %.3g min |D\'| %.3g'
              % (a, b, hw.degree(), sqf, cusp_hit, mind, dmin))
