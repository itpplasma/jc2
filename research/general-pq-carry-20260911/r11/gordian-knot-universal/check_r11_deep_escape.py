"""Independent oracle for R11-15 (every Keller nonautomorphism has a
strictly deep escape divisor).

Predictions stated BEFORE running (see 15-escape-divisors-are-deep.md):
 P1 Theorem 2.1 eq (2), symbolically: with P = p0(z)+u*p1(z)+u^2*p2(z),
    Q = q0(z)+u*q1(z)+u^2*q2(z) and z(u)=z0+z1*u solving P(z(u),u)=p to
    first order (z1 = -p1(z0)/p0'(z0), obtained by an honest series
    expansion and coefficient match, not asserted), the coefficient of u
    in Q - q0(z0), after substituting that z1, equals
    (p0'(z0)*q1(z0) - p1(z0)*q0'(z0)) / p0'(z0).
 P2 W_1 from 07's definition W_nu = sum_{i+j=nu} ( j*p_i'*q_j - i*p_i*q_j' )
    equals p0'*q1 - p1*q0' at nu=1, computed as the literal sum over the
    two admissible index pairs, not hand-typed.
 P3 Corollary 2.2: from the sourced-row theorem W_nu = C*delta_{nu,e} with
    C != 0, e=1 forces W_1 = C (nonzero constant, nowhere vanishing) and
    e>=2 forces W_1 == 0 identically. Checked on the explicit Laurent pair
    P=z, Q=C*u^e/e (whose bracket P_z*Q_u-P_u*Q_z = C*u^(e-1) exactly) for
    e=1,2,3,4: the u^0 coefficient of the bracket (= W_1, since bracket =
    sum_nu W_nu u^(nu-1)) is C at e=1 and 0 for e=2,3,4.
 P4 Lemma 1.1 arithmetic: B := 2g-2+mu+r_infty >= 0 for all g>=0, mu>=1,
    r_infty>=1, and B==0 holds only for (g,mu,r_infty)=(0,1,1). Checked
    exhaustively over g in 0..6, mu in 1..8, r_infty in 1..8.
 P5 Automorphism controls (the (0,1,1) branch): for (P,Q) in
    [(x,y), (x,y+x^2), (x+y^3,y)], partial_Q(Q)=1 and partial_Q(P)=0 where
    partial_Q(f) := (P_x*f_y - P_y*f_x)/kappa, i.e. Q is a local affine
    coordinate on every P-fibre; and, with the explicit polynomial inverse
    (X,Y) of (P,Q), all four inverse identities P(X,Y)=x, Q(X,Y)=y,
    X(P,Q)=x, Y(P,Q)=y hold, witnessing mu=1.
 P6 Non-Keller control: for (P,Q)=(x, x*y), J(P,Q) = P_x*Q_y-P_y*Q_x = x is
    not a nonzero constant, hence not a unit of C[x,y], so partial_Q (which
    needs division by J) cannot be formed and the affine-unramifiedness
    argument of Lemma 1.1 does not start.
No Groebner basis over Q; runs in well under 60 seconds.
"""
import sympy as sp

fails = 0
def report(ok, name):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1

# ---------------------------------------------------------------- P1 -----
z, u, z0, z1 = sp.symbols('z u z0 z1')
p0f, p1f, p2f = sp.Function('p0'), sp.Function('p1'), sp.Function('p2')
q0f, q1f, q2f = sp.Function('q0'), sp.Function('q1'), sp.Function('q2')

zu = z0 + z1*u
P = p0f(zu) + u*p1f(zu) + u**2*p2f(zu)
Q = q0f(zu) + u*q1f(zu) + u**2*q2f(zu)

Pser = sp.expand(sp.series(P, u, 0, 2).removeO().doit())
cu1P = Pser.coeff(u, 1)
z1_sol = sp.solve(sp.Eq(cu1P, 0), z1)[0]          # honest solve, not asserted

p0p = sp.Derivative(p0f(z0), z0)
q0p = sp.Derivative(q0f(z0), z0)
ok1a = sp.simplify(z1_sol - (-p1f(z0)/p0p)) == 0

Qser = sp.expand(sp.series(Q, u, 0, 2).removeO().doit())
cu1Q = Qser.coeff(u, 1).subs(z1, z1_sol)
want1 = (p0p*q1f(z0) - p1f(z0)*q0p) / p0p
ok1b = sp.simplify(cu1Q - want1) == 0
report(ok1a and ok1b, 'P1 Thm 2.1 eq (2): z1 solved from the O(u) condition '
       'on P(z(u),u), then [u^1](Q-q0(z0)) = (p0 q1-p1 q0 )/p0  after subs')

# ---------------------------------------------------------------- P2 -----
def W(nu, pfun, qfun, idxmax):
    """Literal sum_{i+j=nu} ( j*p_i'*q_j - i*p_i*q_j' ), i,j in [0,idxmax]."""
    total = 0
    for i in range(0, idxmax + 1):
        j = nu - i
        if 0 <= j <= idxmax:
            total += j*sp.diff(pfun[i], z)*qfun[j] - i*pfun[i]*sp.diff(qfun[j], z)
    return sp.expand(total)

pfun = {0: p0f(z), 1: p1f(z)}
qfun = {0: q0f(z), 1: q1f(z)}
W1 = W(1, pfun, qfun, 1)
want_W1 = sp.diff(p0f(z), z)*q1f(z) - p1f(z)*sp.diff(q0f(z), z)
report(sp.simplify(W1 - want_W1) == 0,
       "P2 W_1 from the literal i+j=1 sum equals p0 *q1 - p1*q0 ")

# ---------------------------------------------------------------- P3 -----
Csym = sp.Symbol('C', nonzero=True)
ok3, detail3 = True, []
for e in (1, 2, 3, 4):
    Pe, Qe = z, Csym*u**e/e
    bracket = sp.expand(sp.diff(Pe, z)*sp.diff(Qe, u) - sp.diff(Pe, u)*sp.diff(Qe, z))
    bracket_ok = sp.simplify(bracket - Csym*u**(e - 1)) == 0
    w1 = bracket.coeff(u, 0)                       # W_1 = [u^0] of the bracket
    want = Csym if e == 1 else 0
    good = bracket_ok and (sp.simplify(w1 - want) == 0)
    ok3 = ok3 and good
    detail3.append((e, str(w1)))
report(ok3, 'P3 Cor 2.2: bracket = C*u^(e-1) exactly; W_1 = C at e=1 '
       '(nonzero const), W_1 = 0 at e=2,3,4  ' + str(detail3))

# ---------------------------------------------------------------- P4 -----
ok4, bad4 = True, []
for g in range(0, 7):
    for mu in range(1, 9):
        for r in range(1, 9):
            B = 2*g - 2 + mu + r
            if B < 0:
                ok4, bad4 = False, bad4 + [('neg', g, mu, r, B)]
            if (B == 0) != (g == 0 and mu == 1 and r == 1):
                ok4, bad4 = False, bad4 + [('iff', g, mu, r, B)]
report(ok4, 'P4 Lemma 1.1 arithmetic: B=2g-2+mu+r>=0 always, B=0 iff '
       '(g,mu,r)=(0,1,1); exhaustive g<=6, mu,r<=8  ' + str(bad4[:5]))

# ---------------------------------------------------------------- P5 -----
x, y = sp.symbols('x y')

def compose(f, X, Y):
    """f(X(x,y),Y(x,y)) with no variable-clash: route through dummies."""
    xd, yd = sp.symbols('xd_ yd_')
    return sp.expand(f.subs({x: xd, y: yd}, simultaneous=True).subs({xd: X, yd: Y}))

AUTOS = [                          # (P, Q, X, Y) with (X,Y) the explicit inverse
    (x, y, x, y),
    (x, y + x**2, x, y - x**2),
    (x + y**3, y, x - y**3, y),
]
ok5, detail5 = True, []
for (P5, Q5, X5, Y5) in AUTOS:
    Px, Py = sp.diff(P5, x), sp.diff(P5, y)
    Qx, Qy = sp.diff(Q5, x), sp.diff(Q5, y)
    kappa = sp.simplify(Px*Qy - Py*Qx)

    def partial_Q(f):
        fx, fy = sp.diff(f, x), sp.diff(f, y)
        return sp.simplify((Px*fy - Py*fx)/kappa)

    condQ = partial_Q(Q5) == 1
    condP = sp.simplify(partial_Q(P5)) == 0
    id1 = compose(P5, X5, Y5) - x == 0
    id2 = compose(Q5, X5, Y5) - y == 0
    id3 = compose(X5, P5, Q5) - x == 0
    id4 = compose(Y5, P5, Q5) - y == 0
    good = condQ and condP and id1 and id2 and id3 and id4
    ok5 = ok5 and good
    detail5.append((str(P5), str(Q5), good))
report(ok5, 'P5 automorphism controls: partial_Q(Q)=1, partial_Q(P)=0, and '
       'all four inverse identities hold (mu=1)  ' + str(detail5))

# ---------------------------------------------------------------- P6 -----
P6, Q6 = x, x*y
J6 = sp.expand(sp.diff(P6, x)*sp.diff(Q6, y) - sp.diff(P6, y)*sp.diff(Q6, x))
nonconstant = not J6.is_number
not_unit = not (J6.is_number and J6 != 0)
report(nonconstant and not_unit,
       'P6 non-Keller control: J(x,xy) = ' + str(J6) + ' is nonconstant, '
       'hence not a unit of C[x,y], so partial_Q cannot be formed')

print('TOTAL FAILS', fails)
print('SCOPE: exact regressions for R11-15 (Theorem 2.1 eq (2), the row-'
      'operator definition at nu=1, Corollary 2.2, Lemma 1.1 arithmetic, and '
      'its automorphism/non-Keller controls); no proof of Theorem 3.1, '
      'Corollary 3.2/3.3, or JC2.')
