"""INV-B-fibres-5, part 4: controls with independently known answers, end-to-end Keller
check, and the branch analysis at infinity of the 2-characteristic-pair test curve."""
import sympy as sp
x, y, z, u, c = sp.symbols('x y z u c')

def Jb(a, b):
    return sp.expand(sp.diff(a, x)*sp.diff(b, y) - sp.diff(a, y)*sp.diff(b, x))
def nf(p, G):
    return sp.expand(sp.reduced(sp.expand(p), [G], x, y, order='lex')[1])
def solve_prim(G, rhs, N=5):
    mons = [x**i*y**j for i in range(N+1) for j in range(N+1) if i+j <= N]
    ks = sp.symbols('k0:%d' % len(mons))
    g = sum(k*m for k, m in zip(ks, mons))
    R = nf(Jb(g, G) - rhs, G)
    eqs = sp.Poly(R, x, y).coeffs() if R != 0 else []
    sol = sp.solve(eqs, ks, dict=True)
    if not sol:
        return False, None
    s = sol[0]
    gg = sp.expand(g.subs({k: s.get(k, 0) for k in ks}).subs({k: 0 for k in ks}))
    return (nf(Jb(gg, G) - rhs, G) == 0), gg

E = y**2 - x**3 - x - 1                      # elliptic, g=1, n=1
print("=== known-answer controls on the elliptic curve E: y^2 = x^3+x+1 ===")
tests = [
  ("dx  (exact)              rhs = G_y",      sp.diff(E, y)),
  ("x dx (exact)             rhs = x G_y",    sp.expand(x*sp.diff(E, y))),
  ("dy  (exact)              rhs = -G_x",     sp.expand(-sp.diff(E, x))),
  ("dx/(2y) holomorphic      rhs = 1",        sp.Integer(1)),
  ("x dx/(2y) holomorphic    rhs = x",        x),
  ("y dx  (= -x dy)          rhs = y G_y",    sp.expand(y*sp.diff(E, y))),
  ("d(x^2 y) random-exact    rhs = J(x^2 y,G)", Jb(x**2*y, E)),
]
for name, rhs in tests:
    ok, g = solve_prim(E, rhs)
    print(f"  {name:42s} exact ? {'YES' if ok else 'NO '}  {('g='+str(g)) if ok else ''}")

print()
print("=== MUTATION of the criterion (wrong Jacobian sign) on a curve with Ob = 0 ===")
G0 = y - x**2                       # Ob(G0) = 0, true primitive g = xy/3
def solve_prim_mut(G, rhs, N=4):
    mons = [x**i*y**j for i in range(N+1) for j in range(N+1) if i+j <= N]
    ks = sp.symbols('k0:%d' % len(mons))
    g = sum(k*m for k, m in zip(ks, mons))
    bad = sp.expand(sp.diff(g, x)*sp.diff(G, y) + sp.diff(g, y)*sp.diff(G, x))   # WRONG sign
    R = nf(bad - rhs, G)
    eqs = sp.Poly(R, x, y).coeffs() if R != 0 else []
    sol = sp.solve(eqs, ks, dict=True)
    if not sol:
        return False, None
    s = sol[0]
    gg = sp.expand(g.subs({k: s.get(k, 0) for k in ks}).subs({k: 0 for k in ks}))
    return True, gg
ok, gm = solve_prim_mut(G0, sp.expand(y*sp.diff(G0, y)))
print(f"  mutated solver on y-x^2 : solvable={ok}, g={gm};  does it satisfy the TRUE equation? "
      f"{nf(Jb(gm, G0) - y*sp.diff(G0, y), G0) == 0 if ok else 'n/a'}")
print(f"  true solver on y-x^2    : {solve_prim(G0, sp.expand(y*sp.diff(G0,y)))}")

print()
print("=== end-to-end Keller control: P = x + (y+x^3)^2, Q = y + x^3, J = 1 ===")
P = x + (y + x**3)**2; Q = y + x**3
print("   J(P,Q) =", Jb(P, Q))
for cv in (0, 1, -2):
    G = sp.expand(P - cv)
    ok, g = solve_prim(G, sp.expand(y*sp.diff(G, y)), N=6)
    print(f"   fibre P = {cv}: G = {G};  Ob = 0 ? {'YES' if ok else 'NO'};  g = {g}")
print("   (theory: R = primitive of Q dP + x dy, and g = -R|_C up to sign/constant)")

print()
print("=== non-Keller mutation: P = y^2-x^3-x-1 has an elliptic fibre with Ob != 0 ===")
G = sp.expand(E)
ok, g = solve_prim(G, sp.expand(y*sp.diff(G, y)), N=6)
print(f"   fibre P = 0 of the mateless P: Ob = 0 ? {'YES' if ok else 'NO'}  "
      f"-> P admits no polynomial Q with J(P,Q) = const != 0")

print()
print("=== branches at infinity of C6: (y^2-x^3)^2 - x^2 y - 1 ===")
G6 = (y**2 - x**3)**2 - x**2*y - 1
top = sp.Poly(G6, x, y).homogeneous_order()
hom = sum(t*sp.prod([g**e for g, e in zip((x, y), m)])
          for m, t in zip(sp.Poly(G6, x, y).monoms(), sp.Poly(G6, x, y).coeffs())
          if sum(m) == 6)
print("   degree-6 (top) form =", sp.factor(hom), " -> C meets L_inf only at [0:1:0]")
# chart y = 1/w, x = z/w, multiply by w^6
h = sp.expand(sp.simplify(sp.together(G6.subs({x: z/sp.Symbol('w'), y: 1/sp.Symbol('w')})*sp.Symbol('w')**6)))
w = sp.Symbol('w')
print("   local equation at (z,w)=(0,0):", sp.expand(h))
hu = sp.expand(h.subs(w, z**3 + u))
print("   after w = z^3 + u:", sp.expand(hu))
print("   monomials (deg_z, deg_u):", sorted({(m[0], m[1]) for m in sp.Poly(hu, z, u).monoms()}))
print("   Newton polygon lower hull from (0,2) to (11,0): single segment, slope 11/2,")
print("   gcd(2,11)=1 -> ONE Puiseux cycle -> ONE place at infinity, e = 2 over z.")
t = sp.Symbol('t')
# local parameter: z = t^2, u = t^11 * unit -> v(x) = 4, v(y) = 6, v(y^2-x^3) = 7
print("   => v(x)=4, v(y)=6, v(y^2-x^3)=7; semigroup S contains <4,6,7>,")
print("      gaps of <4,6,7> = [1,2,3,5,9], genus 5, conductor 10 = 2g (symmetric).")
