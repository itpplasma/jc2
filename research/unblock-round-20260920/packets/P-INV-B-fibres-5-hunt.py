"""INV-B-fibres-5, part 5: hunt for a counter-curve to Q4
(smooth affine plane curve, one place at infinity, genus >= 1, Ob = 0).
(a) genus-1 model with (v(x),v(y)) = (4,6): image of E\{O} under (u^2, u^3+s).
(b) random members of the one-place family with semigroup <4,6,7> (genus 5)."""
import sympy as sp, random, itertools
x, y, u, s = sp.symbols('x y u s')

def Jb(a, b):
    return sp.expand(sp.diff(a, x)*sp.diff(b, y) - sp.diff(a, y)*sp.diff(b, x))
def nf(p, G):
    return sp.expand(sp.reduced(sp.expand(p), [G], x, y, order='lex')[1])
def smooth(G):
    gb = sp.groebner([G, sp.diff(G, x), sp.diff(G, y)], x, y, order='lex')
    return list(gb.exprs) == [sp.Integer(1)]
def ob_zero(G, N=5):
    mons = [x**i*y**j for i in range(N+1) for j in range(N+1) if i+j <= N]
    ks = sp.symbols('k0:%d' % len(mons))
    g = sum(k*m for k, m in zip(ks, mons))
    R = nf(Jb(g, G) - sp.expand(y*sp.diff(G, y)), G)
    eqs = sp.Poly(R, x, y).coeffs() if R != 0 else []
    sol = sp.solve(eqs, ks, dict=True)
    if not sol:
        return False, None
    s0 = sol[0]
    gg = sp.expand(g.subs({k: s0.get(k, 0) for k in ks}).subs({k: 0 for k in ks}))
    return (nf(Jb(gg, G) - sp.expand(y*sp.diff(G, y)), G) == 0), gg

print("=== (a) genus-1 curve with v(x)=4, v(y)=6: image of E: s^2=u^3+Au+B under (u^2, u^3+s) ===")
for (A, B) in [(1, 1), (0, 1), (-1, 3), (2, -5)]:
    G = sp.expand((y**2 + x**3 - B)**2 - x*(2*x*y + x + A)**2)
    print(f"  A={A}, B={B}: G = {sp.factor(G)}")
    print(f"     top-degree-6 form: "
          f"{sum(c*x**m[0]*y**m[1] for m, c in zip(sp.Poly(G,x,y).monoms(), sp.Poly(G,x,y).coeffs()) if sum(m)==6)}")
    print(f"     deg_y G = {sp.Poly(G, y).degree()}, deg_x G = {sp.Poly(G, x).degree()}")
    sing = sp.groebner([G, sp.diff(G, x), sp.diff(G, y)], x, y, order='lex')
    print(f"     smooth in A^2: {list(sing.exprs) == [sp.Integer(1)]};  singular-locus GB = {list(sing.exprs)[:3]}")
    print()

print("=== (b) random one-place curves with semigroup <4,6,7>, genus 5 ===")
print("    G = (y^2-x^3)^2 + c1 x^2 y + (pole order < 14 terms: 1,x,y,x^2,xy,x^3,y^2)")
random.seed(20260920)
low = [sp.Integer(1), x, y, x**2, x*y, x**3, y**2]
found = []
for trial in range(12):
    c1 = random.choice([-3, -2, -1, 1, 2, 3])
    co = [random.choice([-2, -1, 0, 1, 2]) for _ in low]
    G = sp.expand((y**2 - x**3)**2 + c1*x**2*y + sum(c*m for c, m in zip(co, low)))
    if sp.Poly(G, x, y).degree() != 6:
        continue
    sm = smooth(G)
    if not sm:
        print(f"  trial {trial}: c1={c1}, co={co}  -> singular, skipped")
        continue
    ok, g = ob_zero(G, N=4)
    print(f"  trial {trial}: c1={c1}, co={co}  -> smooth, Ob = 0 ? {'YES' if ok else 'NO'}")
    if ok:
        found.append((G, g))
print("  counter-curves found:", len(found))
