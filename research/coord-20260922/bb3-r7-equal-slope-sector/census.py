# Exact census for the checkpoint pair: C = cusp (t^2,t^3), D_w = (t^4+w1, k t^6 + t + w2), type (4,6).
# Checks (0.1): deg_t h_w = 12 with lc independent of w iff k^2 != 1 (distinct kappa); and (N) at a
# generic rational w: h squarefree, no mutual point at C's cusp, and no mutual point at a node of D_w.
import sympy as sp, sys
t, s, x, y, w1, w2 = sp.symbols('t s x y w1 w2')
def h(k, W1, W2):
    return sp.expand((k*t**6 + t + W2)**2 - (t**4 + W1)**3)
for k in [2, 1, -1, sp.Rational(1, 2)]:
    H = sp.Poly(h(k, w1, w2), t)
    print('k=%s deg_t h=%d lc=%s' % (k, H.degree(), sp.factor(H.LC())))
k = 2; W1 = sp.Rational(2, 7) + 3*sp.I/11; W2 = -sp.Rational(5, 13) + sp.I/3
H = sp.Poly(h(k, W1, W2), t, extension=sp.I)
g = sp.gcd(H, H.diff(t))
print('generic w: deg h', H.degree(), 'gcd(h,h\') degree', sp.Poly(g, t).degree())
# mutual point at the cusp (0,0): t^4+W1=0 and k t^6+t+W2=0 common root?
print('cusp hit:', sp.Poly(sp.resultant(t**4 + W1, k*t**6 + t + W2, t), t).as_expr() == 0)
# nodes of D_w: pairs t != s with p(t)=p(s), q(t)=q(s); divided differences
P = sp.cancel(((t**4) - (s**4))/(t - s)); Q = sp.cancel(((k*t**6 + t) - (k*s**6 + s))/(t - s))
R = sp.Poly(sp.resultant(P, Q, s), t)
print('node-param poly degree', R.degree(), ' (16 = 2*delta expected for delta=8)')
Rr = sp.Poly(sp.resultant(R.as_expr(), H.as_expr(), t), ) if False else None
# does a mutual point sit at a node parameter? resultant of R(t) and h(t) (w enters h only)
res = sp.resultant(R.as_expr(), H.as_expr(), t)
print('mutual point at a node of D:', sp.simplify(res) == 0)
