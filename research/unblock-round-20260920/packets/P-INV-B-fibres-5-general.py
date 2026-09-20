"""INV-B-fibres-5, part 3: general criterion on an affine plane curve C = {G=0}:

   Omega^1(C) = (O dx + O dy)/O dG,  dx = G_y w0, dy = -G_x w0 on the smooth locus.
   Ob(C) = [x dy] = -[y dx] = 0  <=>  exists g in C[x,y] with  J(g,G) = y G_y  mod (G),
   where J(g,G) = g_x G_y - g_y G_x.   ({G} is a Groebner basis of (G), so the
   remainder of multivariate division by G is a canonical normal form.)"""
import sympy as sp

x, y = sp.symbols('x y')

def J(a, b):
    return sp.expand(sp.diff(a, x)*sp.diff(b, y) - sp.diff(a, y)*sp.diff(b, x))

def nf(p, G):
    return sp.expand(sp.reduced(sp.expand(p), [G], x, y, order='lex')[1])

def ob_test(name, G, N=5, rhs=None, verbose=True):
    """Return (solvable, g) for J(g,G) = rhs mod G with deg g <= N; rhs defaults to y*G_y."""
    if rhs is None:
        rhs = sp.expand(y*sp.diff(G, y))
    mons = [x**i*y**j for i in range(N+1) for j in range(N+1) if i+j <= N]
    cs = sp.symbols('k0:%d' % len(mons))
    g = sum(c*m for c, m in zip(cs, mons))
    R = nf(J(g, G) - rhs, G)
    eqs = sp.Poly(R, x, y).coeffs() if R != 0 else []
    sol = sp.solve(eqs, cs, dict=True)
    ok = bool(sol)
    gg = None
    if ok:
        s = sol[0]
        gg = sp.expand(g.subs({c: s.get(c, 0) for c in cs}).subs({c: 0 for c in cs}))
        chk = nf(J(gg, G) - rhs, G)
        ok = (chk == 0)
    if verbose:
        print(f"  {name:52s} Ob = 0 ? {'YES' if ok else 'NO '}   " +
              (f"g = {gg}" if ok else ""))
    return ok, gg

def singular_check(name, G):
    gb = sp.groebner([G, sp.diff(G, x), sp.diff(G, y)], x, y, order='lex')
    print(f"  {name:52s} singular locus GB = {list(gb.exprs)}  -> smooth in A^2: {list(gb.exprs) == [sp.Integer(1)]}")

print("=== smoothness of the test curves (Groebner: <G,G_x,G_y> = (1) means smooth in A^2) ===")
curves = {
 "line y - x^2 (g=0,n=1, H^1_dR=0)":            y - x**2,
 "conic y^2 - (x^2-1) (g=0,n=2)":               y**2 - x**2 + 1,
 "hyperbola x*y - 1 (g=0,n=2)":                 x*y - 1,
 "x*y^2 - 1 (g=0,n=2, quasi-hom. weights 2,-1)":x*y**2 - 1,
 "elliptic y^2 - x^3 - x - 1 (g=1,n=1)":        y**2 - x**3 - x - 1,
 "y^2 - (x^4-1) (g=1,n=2)":                     y**2 - x**4 + 1,
 "y^2 - (x^5-x-1) (g=2,n=1)":                   y**2 - x**5 + x + 1,
 "Fermat cubic x^3+y^3-1 (g=1,n=3)":            x**3 + y**3 - 1,
 "Fermat quartic x^4+y^4-1 (g=3,n=4)":          x**4 + y**4 - 1,
 "2-char-pair one-place (y^2-x^3)^2-x^2y-1":    (y**2 - x**3)**2 - x**2*y - 1,
}
for k, G in curves.items():
    singular_check(k, G)

print()
print("=== Ob test (search for a primitive g of y dx, deg g <= N) ===")
for k, G in curves.items():
    ob_test(k, G, N=5)

print()
print("=== POSITIVE controls: quasi-homogeneous curves must give Ob = 0 exactly ===")
qh = {"x*y^2-1 (w=(2,-1), D=0)": (x*y**2 - 1, 2, -1),
      "y-x^2 (w=(1,2), D=2)":    (y - x**2, 1, 2),
      "y^2-x^3 (w=(2,3), D=6, singular)": (y**2 - x**3, 2, 3),
      "x^2*y^3-1 (w=(3,-2), D=0)": (x**2*y**3 - 1, 3, -2)}
for k, (G, w1, w2) in qh.items():
    eul = sp.expand(w1*x*sp.diff(G, x) + w2*y*sp.diff(G, y))
    r = sp.simplify(sp.cancel(eul/G))
    ident = nf(sp.expand((w1 + w2)*(-x*sp.diff(G, x)) - w2*(y*sp.diff(G, y) - x*sp.diff(G, x))), G)
    print(f"  {k:40s} w1 x G_x + w2 y G_y = ({r}) G ; "
          f"(w1+w2)[x dy] - w2 [d(xy)] == 0 mod G : {ident == 0}")

print()
print("=== MUTATION control: replace the right-hand side y G_y by y G_y + 1 ===")
for k in ["x*y^2 - 1 (g=0,n=2, quasi-hom. weights 2,-1)", "line y - x^2 (g=0,n=1, H^1_dR=0)"]:
    G = curves[k]
    ob_test("MUT " + k, G, N=5, rhs=sp.expand(y*sp.diff(G, y) + 1))
