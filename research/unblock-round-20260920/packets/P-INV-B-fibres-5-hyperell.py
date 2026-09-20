"""INV-B-fibres-5, part 2: Ob(C) = [x dy] on C : y^2 = f(x), f squarefree, deg f = d.
Omega^1(C) = O(C).(dx/y);  d(u(x)+v(x)y) = [u'y + v'f + v f'/2] (dx/y).
y dx = f (dx/y),  x dy = (x f'/2)(dx/y),  d(xy) = (f + x f'/2)(dx/y).
H^1_dR(C) = C[x] / W,  W = span{ k x^(k-1) f + x^k f'/2 : k >= 0 }   (the y-part quotient is 0).
Basis of C[x]/W : x^0,...,x^(d-2)  (dim d-1 = 2g + n - 1)."""
import sympy as sp

x = sp.symbols('x')

def reduce_class(w, f, d):
    """Reduce w(x) modulo W into the basis x^0..x^(d-2)."""
    fp = sp.diff(f, x)
    w = sp.expand(w)
    rels = {}                      # leading degree -> (relation poly)
    for k in range(0, 12):
        r = sp.expand(k*x**(k-1)*f + x**k*fp/2) if k >= 1 else sp.expand(fp/2)
        rels[sp.Poly(r, x).degree()] = r
    changed = True
    while True:
        p = sp.Poly(sp.expand(w), x)
        if p.is_zero or p.degree() <= d-2:
            break
        n = p.degree()
        r = rels[n]
        c = p.LC()/sp.Poly(r, x).LC()
        w = sp.expand(w - c*r)
    return sp.expand(w)

def report(d, coeffs=None):
    a = sp.symbols('a0:%d' % (d+1))
    f = sum(a[i]*x**i for i in range(d+1))
    if coeffs is not None:
        f = sum(coeffs[i]*x**i for i in range(d+1))
    fp = sp.diff(f, x)
    Ob_rep = sp.expand(-f)          # Ob = [x dy] = -[y dx] = -[f (dx/y)]
    red = sp.simplify(reduce_class(Ob_rep, f, d))
    print(f"--- d = {d}, f = {sp.expand(f)}")
    print(f"    g = {(d-1)//2}, n = {1 if d % 2 else 2}, dim H^1_dR = {d-1}")
    P = sp.Poly(red, x)
    print("    Ob in basis [x^i dx/y]_{i=0..%d} :" % (d-2))
    for i in range(d-1):
        print(f"       coeff of x^{i} dx/y : {sp.simplify(sp.factor(P.coeff_monomial(x**i)))}")
    return red

print("=== symbolic Ob for y^2 = f_d(x) ===")
for d in (2, 3, 4, 5):
    report(d)
    print()

print("=== criterion: Ob = 0 <=> exists v in C[x] with v' f + v f'/2 = f ===")
print("    (v = (2/(d+2))(x-x0), f = c (x-x0)^d is the announced solution)")
for d in (2, 3, 4, 5):
    x0, cc = sp.symbols('x0 c')
    f = cc*(x - x0)**d
    v = sp.Rational(2, d+2)*(x - x0)
    print(f"  d={d}: v'f + v f'/2 - f  =",
          sp.simplify(sp.expand(sp.diff(v, x)*f + v*sp.diff(f, x)/2 - f)))
print()

print("=== converse: solve Ob = 0 for the coefficients of f ===")
for d in (2, 3, 4, 5):
    a = sp.symbols('a0:%d' % (d+1))
    f = sum(a[i]*x**i for i in range(d+1))
    red = sp.Poly(sp.simplify(reduce_class(sp.expand(-f), f, d)), x)
    eqs = [sp.numer(sp.together(red.coeff_monomial(x**i))) for i in range(d-1)]
    sol = sp.solve(eqs, a[:d], dict=True)
    print(f"  d={d}: solutions (a_d free):")
    for s0 in sol:
        fs = sp.factor(sp.expand(f.subs(s0)))
        print(f"     {s0}  ->  f = {fs}")
        x0 = -a[d-1]/(d*a[d])
        print(f"     f - a_d*(x-x0)^d with x0=-a_(d-1)/(d a_d): {sp.simplify(fs - a[d]*(x - x0)**d)}")
