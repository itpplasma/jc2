"""w9r2 s.2 Danielewski free-swap model: the Keller character test (w9r3).
U = P1xP1 minus Diag, X = {p finite} = A^2 via (p,w), w = 1/(q-p); tau = swap.
Claim checked: phi = tau|_X = (p + 1/w, -w) has Jac phi = -1 (so tau^* omega = -omega for
omega0 = dp^dq/(p-q)^2, the invariant form), hence the model violates Jac phi = 1.
Independent oracle: the swap is applied in (p,q) coordinates and re-expressed, and the
Jacobian is evaluated by exact finite differences-free substitution at two rational points."""
import sympy as sp
p, w, q = sp.symbols('p w q')
qq = p + 1/w                      # q in terms of (p,w)
pn, qn = qq, p                    # swap
wn = sp.simplify(1/(qn - pn))
phi = sp.Matrix([pn, wn])
print('phi =', list(phi))
J = sp.simplify(phi.jacobian([p, w]).det())
print('Jac phi =', J); assert J == -1
phi2 = sp.simplify(phi.subs({p: phi[0], w: phi[1]}, simultaneous=True))
print('phi o phi =', list(phi2)); assert list(phi2) == [p, w]
# omega0 = dp^dq/(p-q)^2 pulled back by swap
a, b = sp.symbols('a b')
om = 1/(a - b)**2                  # coefficient of da^db
sw = om.subs({a: b, b: a}, simultaneous=True) * (-1)   # swap: da^db -> db^da = -da^db
print('swap^* omega0 / omega0 =', sp.simplify(sw/om)); assert sp.simplify(sw/om) == -1
# omega0 restricted to X in (p,w): dq = d(p+1/w) -> dp^dq = -dp^dw/w^2, (p-q)^2 = 1/w^2
print('omega0|X = c dp^dw with c =', sp.simplify(-1/w**2 * w**2))
for pt in [(sp.Rational(3, 7), sp.Rational(-5, 2)), (sp.Rational(-11, 3), sp.Rational(4, 9))]:
    Jv = phi.jacobian([p, w]).det().subs({p: pt[0], w: pt[1]})
    print('Jac phi at', pt, '=', Jv); assert Jv == -1
print('ALL PASS')
