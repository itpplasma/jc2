# (0.1) and (N) census for every instance used in run.log: C=(t^2,t^3), D_w=(t^4+w1, k t^qd + t^ee + w2).
# Prints deg_t h_w and lc for symbolic w, then at the fixed rational w: squarefree h, C-cusp avoided,
# no mutual point at a singular parameter of D (divided-difference resultant, and t=0 for ee>=2).
import sympy as sp
t, s, w1, w2 = sp.symbols('t s w1 w2')
W1 = sp.Rational(2, 7) + 3*sp.I/11; W2 = -sp.Rational(5, 13) + sp.I/3
for (k, ee, qd) in [(2,1,6), (1,1,6), (2,5,6), (1,5,6), (2,3,6), (1,1,10)]:
    q = k*t**qd + t**ee
    Hs = sp.Poly(sp.expand((q + w2)**2 - (t**4 + w1)**3), t)
    H = sp.Poly(sp.expand((q + W2)**2 - (t**4 + W1)**3), t, extension=sp.I)
    sqf = sp.Poly(sp.gcd(H, H.diff(t)), t).degree() == 0
    cusp = sp.resultant(t**4 + W1, q + W2, t) != 0
    P = sp.cancel((t**4 - s**4)/(t - s)); Q = sp.cancel((q - q.subs(t, s))/(t - s))
    R = sp.Poly(sp.resultant(P, Q, s), t)
    nodefree = sp.simplify(sp.resultant(R.as_expr(), H.as_expr(), t)) != 0 and H.eval(0) != 0
    print('k=%s ee=%s qd=%s: deg h_w=%d lc=%s | at w: squarefree=%s avoids C-cusp=%s avoids D-sing=%s'
          % (k, ee, qd, Hs.degree(), Hs.LC(), sqf, cusp, nodefree))
