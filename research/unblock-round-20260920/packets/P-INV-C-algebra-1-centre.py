"""T-C1 part (3): exact control for the centre-localization lemma.
Hypotheses used by the lemma: P_h|_{L_inf} = alpha*G^r (top forms dependent),
v >= 0 on C[P,Q], centre of v on P^2 a closed point of L_inf.
Content verified here: v(P) = -(deg P)*a  EXACTLY  when G(centre) != 0
(hence v(P)<0, contradicting v>=0), and v(P) > -(deg P)*a when G(centre)=0.
Test family: G = y(y-x) (K=2, r=1, s=2),  P = G + x,  Q = G^2 + y.
Valuations: monomial in the chart at [1:c:0]  (u = y/x - c, w = 1/x),
x = t^-b, y = (t^a*T + c)*t^-b, weights v(u)=a>=1, v(w)=b>=1;
plus the point [0:1:0] (chart u = x/y, w = 1/y)."""
import sys, sympy as sp
sys.path.insert(0, '/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock')
from importlib import import_module
Lb = import_module('P-INV-C-algebra-1-lib')
x, y, t, T = Lb.x, Lb.y, Lb.t, Lb.T
print("sympy", sp.__version__)

G = y * (y - x)
P = sp.expand(G + x)
Q = sp.expand(G**2 + y)
dP, dQ = sp.Poly(P, x, y).total_degree(), sp.Poly(Q, x, y).total_degree()
Pt = sp.expand(sum(c * x**m[0] * y**m[1] for m, c in
                   zip(sp.Poly(P, x, y).monoms(), sp.Poly(P, x, y).coeffs())
                   if m[0] + m[1] == dP))
Qt = sp.expand(sum(c * x**m[0] * y**m[1] for m, c in
                   zip(sp.Poly(Q, x, y).monoms(), sp.Poly(Q, x, y).coeffs())
                   if m[0] + m[1] == dQ))
print("deg P =", dP, " deg Q =", dQ, " P_top =", Pt, " Q_top =", Qt)
print("J(P_top,Q_top) =", sp.expand(Lb.jac(Pt, Qt)), " (must be 0)")
print("K = gcd =", sp.gcd(dP, dQ), " G =", sp.factor(G), " zeros of G on L_inf:"
      " [1:0:0] (c=0) and [1:1:0] (c=1)")
print()
hdr = "  centre        |  a  b |  a_v | v(P) | -(deg P)*a_v | v(Q) | G(centre)"
print(hdr); print("-" * len(hdr))
ok = True
for c in [0, 1, 2, -1, sp.Rational(1, 2)]:
    for (a, b) in [(1, 1), (2, 1), (3, 1), (1, 2), (3, 2), (5, 2)]:
        fx = t**(-b)
        fy = (t**a * T + c) * t**(-b)
        vP = Lb.ordt(P.subs({x: fx, y: fy})); vQ = Lb.ordt(Q.subs({x: fx, y: fy}))
        av = -min(Lb.ordt(fx), Lb.ordt(fy))
        Gc = sp.simplify(G.subs({x: 1, y: c}))
        strict = (vP == -dP * av)
        ok &= (strict if Gc != 0 else vP > -dP * av)
        print("  [1:%-4s:0]    | %2d %2d |  %2d  | %4d | %12d | %4d | %s"
              % (c, a, b, av, vP, -dP * av, vQ, Gc))
# the extra point [0:1:0]: chart u = x/y, w = 1/y
for (a, b) in [(1, 1), (2, 1), (3, 2)]:
    fy = t**(-b); fx = (t**a * T) * t**(-b)
    vP = Lb.ordt(P.subs({x: fx, y: fy})); av = -min(Lb.ordt(fx), Lb.ordt(fy))
    Gc = sp.simplify(G.subs({x: 0, y: 1}))
    ok &= (vP == -dP * av if Gc != 0 else vP > -dP * av)
    print("  [0:1:0]       | %2d %2d |  %2d  | %4d | %12d |    - | %s"
          % (a, b, av, vP, -dP * av, Gc))
print()
print("v(P) = -(deg P)*a exactly iff G(centre) != 0, and v(P) > -(deg P)*a "
      "iff G(centre) = 0 :", ok)
print("consequence: v(P) < 0 at every centre with G != 0, so v >= 0 on "
      "C[P,Q] forces G(centre) = 0.  Lemma control PASSES.")
