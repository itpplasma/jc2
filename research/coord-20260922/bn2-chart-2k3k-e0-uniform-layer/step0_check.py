# Step-0 checks (exact over Q, sympy). Run: timeout 120 python3 step0_check.py
import sympy as sp, random
x, y, X, Y = sp.symbols('x y X Y')
J = lambda f, g, u=x, v=y: sp.expand(sp.diff(f, u)*sp.diff(g, v) - sp.diff(f, v)*sp.diff(g, u))

# (1) even pullback: J(P(x^2/2,y),Q(x^2/2,y)) = x*J(P,Q)(x^2/2,y); behavioural test on a
#     random tame automorphism (Keller pair with J=const)
P = X + (Y + 3*X**2)**3; Q = Y + 3*X**2           # tame, J(P,Q) = const
c0 = J(P, Q, X, Y); assert sp.simplify(c0).is_number, c0
A = P.subs({X: x**2/2, Y: y}); B = Q.subs({X: x**2/2, Y: y})
print("(1) J(P,Q)=", c0, " J(A,B)/x =", sp.factor(J(A, B)/x))

# (2) layer-1 (C1 'LF') solvability for the even (T3) shapes S=y(y^2-b x^2)^m:
#     generic linear solve of J(S,rho)=x*S^2, rho a form of degree k+3.  Independent of C1's rule.
def lf(S, k):
    cs = sp.symbols('r0:%d' % (k+4))
    rho = sum(cs[i]*x**i*y**(k+3-i) for i in range(k+4))
    eqs = sp.Poly(J(S, rho) - x*S**2, x, y).coeffs()
    sol = sp.linsolve(eqs, cs)
    return sol
b = sp.Rational(5, 7)
for m in (2, 3, 4):
    k = 2*m + 1; S = sp.expand(y*(y**2 - b*x**2)**m)
    sol = lf(S, k)
    ok = sol != sp.EmptySet
    rho = None
    if ok:
        (vals,) = list(sol); free = set().union(*[sp.sympify(v).free_symbols for v in vals]) - {x, y}
        print("(2) m=%d k=%d LF solvable=%s free params=%d" % (m, k, ok, len(free)))
    else:
        print("(2) m=%d k=%d LF solvable=False" % (m, k))
# control: m=1 (k=3) must be excluded by C1 (3m_i=k)
print("(2c) m=1 control LF solvable =", lf(sp.expand(y*(y**2-b*x**2)), 3) != sp.EmptySet)

# (3) graded automorphism sigma: X -> (y^2 - X)/b' maps U=y(y^2-b'X)^m to y*X^m (weights (2,1))
bp = 2*b; m = 3; U = y*(y**2 - bp*X)**m
print("(3) U(sigma) =", sp.factor(U.subs(X, (y**2 - X)/bp)))

# (4) psi(x,y)=(1/x, x^3 y) has Jacobian -x; pullback of a Laurent Keller pair (cone i<=3j)
psi = {X: 1/x, Y: x**3*y}
print("(4) det Dpsi =", sp.factor(J(1/x, x**3*y)))
P4 = X*Y + Y**2*X**3; Q4 = Y            # J_{X,Y}(P4,Q4) = Y + 3 X^2 Y^2 (not Keller; test only the chain rule)
lhs = J(P4.subs(psi), Q4.subs(psi)); rhs = sp.expand(-x*J(P4, Q4, X, Y).subs(psi))
print("(4) chain rule J(A,B) = -x J(P,Q)(psi):", sp.simplify(lhs - rhs) == 0)

# (5) the model (A,B,R*)=(S^2,S^3,rho) satisfies J(A,R*)=2c x B for every c when R* is NOT
#     tied to B^2-A^3: even (T3), m=2, rho from the LF solve with c=1 (scale by c).
m = 2; k = 5; S = sp.expand(y*(y**2 - b*x**2)**m)
(vals,) = list(lf(S, k)); rho = sum(v*x**i*y**(k+3-i) for i, v in enumerate(vals))
for c in (1, 3, -2):
    print("(5) c=%d: J(S^2, c*rho/2*2) - 2c x S^3 =" % c, sp.expand(J(S**2, c*rho) - 2*c*x*S**3))
print("(5) but B^2-A^3 for the model =", sp.expand((S**3)**2 - (S**2)**3), "(not rho)")

# (6) full even e=0 survivor family S=y^eps (y^2-b x^2)^m, gcd(eps,m)=1: C1 rule predicts
#     LF solvable iff (eps,m)!=(1,1); linear-solve oracle:
for (eps, m) in [(1, 1), (2, 1), (1, 2), (3, 1), (3, 2), (2, 3), (1, 3), (4, 1)]:
    k = eps + 2*m; S = sp.expand(y**eps*(y**2 - b*x**2)**m)
    print("(6) eps=%d m=%d k=%d LF solvable=%s rule=%s" % (eps, m, k, lf(S, k) != sp.EmptySet, (eps, m) != (1, 1)))
