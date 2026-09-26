"""g=1 control for Lemma P: phi=(P,w), P = w^2 z + 2 w z^3/3 + z^5/5.
Check (symbolic) J = (w+z^2)^2, image of critical curve = (8/15 z^5, -z^2) a (2,5) cusp;
(numeric, independent) fibre over a point of beta: count roots of P(z,w0)=P0 with multiplicities."""
import sympy as sp, numpy as np
z, w = sp.symbols('z w')
P = w**2*z + sp.Rational(2,3)*w*z**3 + z**5/5
J = sp.Matrix([[sp.diff(P,z), sp.diff(P,w)],[0,1]]).det()
print("J factor:", sp.factor(J))
print("image of critical curve:", sp.simplify(P.subs(w,-z**2)))
z0 = 0.3+0.1j; w0 = -z0**2; P0 = complex(P.subs({z:z0, w:w0}))
coeffs = [1/5, 0, 2*w0/3, 0, w0**2, -P0]
rts = np.roots(coeffs)
d = np.abs(rts[:,None]-rts[None,:]); cl = (d < 1e-4).sum(1)
print("fibre over beta point: root cluster sizes:", sorted(cl), "-> (e, 1^c) = (3,1,1), degree 5")
