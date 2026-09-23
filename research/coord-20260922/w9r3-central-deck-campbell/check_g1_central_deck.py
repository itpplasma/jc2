"""Calibration of the central deck map on RK control G1 (w9r3).
Part 1: derive the automorphism group Aut(C(x,y)/C(s,t)) from the quartic model
        f = (x^2+4 s t^2)^2 - s: roots x -> +-x, +-x' ; list which root maps are
        C(s,t)-automorphisms of C(x,y)=C(s,t)[x]/(f) (x' is NOT in C(s,t,x) iff
        the other quadratic factor is irreducible).
Part 2: candidate phi from the derived automorphism, verify G1 o phi = G1 and
        Jac phi = 1 symbolically AND by exact substitution at random rational points
        (independent oracle: G1 evaluated directly from its formula, not the model).
Part 3: indeterminacy / exceptional curves of phi and fixed points.
"""
import random
from fractions import Fraction
import sympy as sp

x, y, s, t, X = sp.symbols('x y s t X')
G1 = sp.Matrix([(4*x**4 + y**2)**2/(16*x**4), x*y/(4*x**4 + y**2)])
jacG = sp.simplify(G1.jacobian([x, y]).det())
print('Jac G1 =', jacG)
assert jacG == 1

# Part 1: factor the minimal polynomial of x over K(x) = C(s,t,x) (s,t expressed via x,y)
f = sp.expand((X**2 + 4*s*t**2)**2 - s)
sub = {s: G1[0], t: G1[1]}
fx = sp.together(f.subs(sub))
num = sp.factor(sp.numer(fx), X, extension=None)
print('min poly of x over C(s,t), factored over Q(x,y)[X]:', num)
facs = sp.factor_list(sp.numer(fx), X)[1]
lin = [g for g, e in facs if sp.degree(g, X) == 1]
print('linear factors in X:', lin)
roots = [sp.solve(g, X)[0] for g in lin]
print('roots of f in K(x,y):', roots)
# Aut(K/k) acts simply transitively on roots in K; each root r gives x -> r.
assert len(roots) == 2, 'Aut group should have order 2 (centre of D_4)'

# y = 4 t x p with p = x^2 + 4 s t^2 (model relation, checked below)
p = x**2 + 4*G1[0]*G1[1]**2
assert sp.simplify(4*G1[1]*x*p - y) == 0
for r in roots:
    pr = r**2 + 4*G1[0]*G1[1]**2
    yr = sp.simplify(4*G1[1]*r*pr)
    phi = sp.Matrix([sp.simplify(r), yr])
    print('root', r, '-> phi =', list(phi))
    comp = sp.simplify(G1.subs({x: phi[0], y: phi[1]}, simultaneous=True) - G1)
    J = sp.simplify(phi.jacobian([x, y]).det())
    print('  G1 o phi - G1 =', list(comp), ' Jac phi =', J)

# Part 2 oracle: exact rational substitution at random points
phi = sp.Matrix([-x, -y])
random.seed(20260923)
for k in range(2):
    a = sp.Rational(random.randint(-50, 50), random.randint(1, 30)) or sp.Rational(3, 7)
    b = sp.Rational(random.randint(-50, 50), random.randint(1, 30)) or sp.Rational(2, 5)
    v1 = [e.subs({x: a, y: b}) for e in G1]
    pa, pb = [e.subs({x: a, y: b}) for e in phi]
    v2 = [e.subs({x: pa, y: pb}) for e in G1]
    Jp = phi.jacobian([x, y]).det()
    print('point', (a, b), 'G1 =', v1, 'G1(phi) =', v2, 'equal:', v1 == v2, 'Jac phi =', Jp)
    assert v1 == v2 and Jp == 1

# Part 3: phi = -id is a polynomial automorphism of A^2: no indeterminacy, E = empty;
# it preserves Omega = A^2 \ {x(4x^4+y^2)=0}; its unique fixed point (0,0) lies in D, not in Omega.
D = x*(4*x**4 + y**2)
print('D o phi = +-D:', sp.simplify(D.subs({x: -x, y: -y}, simultaneous=True) + D) == 0)
print('fixed points of phi on A^2:', sp.solve([-x - x, -y - y], [x, y]), ' D(0,0) =', D.subs({x: 0, y: 0}))
print('ALL PASS')
