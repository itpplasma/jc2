# Checks for the weight lemma on A = C[y, xy, x^2 y, x^3 y - x], wt x = 1, wt y = -2.
import sympy as sp
x, y, z = sp.symbols('x y z')
def J(f, g):
    return sp.expand(sp.diff(f, x)*sp.diff(g, y) - sp.diff(f, y)*sp.diff(g, x))
def inA(f):
    # f in A iff f(1/t, t^2 + w t^3) is a polynomial in t, w (packet, Proposition 1)
    t, w = sp.symbols('t w')
    h = sp.together(sp.expand(f.subs({x: 1/t, y: t**2 + w*t**3}, simultaneous=True)))
    plane = sp.denom(sp.together(sp.expand(f))).free_symbols.isdisjoint({x, y})
    return plane and sp.denom(h).free_symbols.isdisjoint({t, w})
# (1) bracket formula J(x^a F(z), x^b G(z)) = x^(a+b+1) (a F G' - b F' G), z = x^2 y
F, G = sp.Function('F'), sp.Function('G')
for a in range(-3, 4):
    for b in range(-3, 4):
        f = x**a*(z**2 + 3*z + 5); g = x**b*(2*z**3 - z + 7)
        lhs = J(f.subs(z, x**2*y), g.subs(z, x**2*y))
        Fz, Gz = z**2 + 3*z + 5, 2*z**3 - z + 7
        rhs = (x**(a+b+1)*(a*Fz*sp.diff(Gz, z) - b*sp.diff(Fz, z)*Gz)).subs(z, x**2*y)
        assert sp.simplify(lhs - rhs) == 0
print("bracket formula: ok for a,b in -3..3")
# (2) graded pieces: X^n C[z] (n >= 0) and x^-m z^ceil(m/2) C[z] lie in A; one power less does not
X = x**3*y - x
for n in range(0, 5):
    assert inA(sp.expand(X**n*(x**2*y)**2))
    if n > 0:
        assert not inA(sp.expand(x**n*(x**2*y - 1)**(n-1)))
for m in range(1, 6):
    k = -(-m//2)
    assert inA(sp.expand(x**(-m)*(x**2*y)**k))
    assert not inA(sp.expand(x**(-m)*(x**2*y)**(k-1)))
print("graded pieces: ok")
# (3) J(z, X) = -x^2 (z - 1): pairs in C[z, X] have J vanishing on x = 0
print("J(z,X) =", sp.factor(J(x**2*y, X)))
