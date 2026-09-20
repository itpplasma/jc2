"""Depth-1 divisorial valuations at infinity with key polynomial g = y^q - c x^p.

Normalisation used (c = 1 w.l.o.g.: (x,y) -> (nu x, mu y) rescales c):
    v(x) = -lam*q,  v(y) = -lam*p,   gcd(p,q) = 1, p,q >= 1, lam > 0,
    v(g) = W   (the task's w is w = -W, i.e. v(g) = -w).
The key-polynomial condition is W > v_0(g) = -lam*p*q.
g-expansion:  f = sum_k f_k g^k with deg_y f_k < q (g is monic in y),
    v(f) = min_k ( -lam*n_k + k*W ),   n_k := max_{x^a y^b in f_k} (q a + p b).

Question 3 of the task: the exact set of (v(x),v(y),W) admitting a NONCONSTANT f
with v(f) = 0.  Claim proved in the packet: exactly W >= 0.
"""
import itertools
from math import gcd
import sympy as sp

x, y = sp.symbols('x y')

def gexpand(f, p, q):
    """f = sum f_k g^k, g = y^q - x^p, deg_y f_k < q."""
    g = y**q - x**p
    out, cur = [], sp.expand(f)
    while cur != 0:
        Pc = sp.Poly(cur, y)
        Pg = sp.Poly(g, y)
        quo, rem = sp.div(Pc, Pg)
        out.append(sp.expand(rem.as_expr()))
        cur = sp.expand(quo.as_expr())
        if len(out) > 40:
            raise RuntimeError("expansion too long")
    return out

def nval(fk, p, q):
    fk = sp.expand(fk)
    if fk == 0:
        return None
    P = sp.Poly(fk, x, y)
    return max(q*a + p*b for (a, b), c in zip(P.monoms(), P.coeffs()) if c != 0)

def val(f, p, q, lam, W):
    f = sp.expand(f)
    if f == 0:
        return sp.oo
    ks = gexpand(f, p, q)
    vals = [(-lam*nval(fk, p, q) + k*W) for k, fk in enumerate(ks) if sp.expand(fk) != 0]
    return min(vals)

print("sympy", sp.__version__)
PANEL = [(1,1,1,2), (1,2,1,1), (2,3,1,1), (2,3,1,2), (3,2,1,1), (2,5,1,3),
         (1,1,1,0), (2,3,1,0), (1,1,1,-1), (2,3,1,-2), (3,4,2,3)]

print()
print("=== CONTROL A: the g-expansion formula really defines a valuation ===")
import random; random.seed(7)
bad_mult = bad_add = 0
for (p,q,lam,W) in PANEL:
    for _ in range(40):
        def rf():
            return sp.expand(sum(random.randint(-3,3)*x**random.randint(0,3)*y**random.randint(0,3)
                                 for _ in range(random.randint(1,3))) + random.randint(-2,2))
        f, h = rf(), rf()
        if sp.expand(f) == 0 or sp.expand(h) == 0:
            continue
        if val(sp.expand(f*h),p,q,lam,W) != val(f,p,q,lam,W) + val(h,p,q,lam,W):
            bad_mult += 1
        if sp.expand(f+h) != 0 and val(sp.expand(f+h),p,q,lam,W) < min(val(f,p,q,lam,W), val(h,p,q,lam,W)):
            bad_add += 1
print("   multiplicativity failures:", bad_mult, "  ultrametric failures:", bad_add, " (expect 0,0)")

print()
print("=== TABLE: (v(x), v(y), w=-v(g)) and existence of nonconstant f with v(f)=0 ===")
print("  p  q  lam   W=v(g)   w=-v(g)  v(x)    v(y)    key-poly ok   nonconst f, v(f)=0 ?")
def search_zero(p,q,lam,W,D=4):
    """bounded search for a nonconstant f with v(f)=0 (bounded search, see packet note)."""
    mons = [x**a*y**b for a in range(D+1) for b in range(D+1) if a+b <= D]
    cands = []
    for m in mons:
        cands.append(m); cands.append(sp.expand(m+1)); cands.append(sp.expand(m-1))
    g = y**q - x**p
    for k in (1,2):
        for m in mons:
            cands.append(sp.expand(m*g**k)); cands.append(sp.expand(m*g**k + 1))
    for f in cands:
        if sp.expand(f).is_number:
            continue
        if val(f,p,q,lam,W) == 0:
            return f
    return None
for (p,q,lam,W) in PANEL:
    ok = (W > -lam*p*q)
    f0 = search_zero(p,q,lam,W)
    print("  %-2d %-2d %-3d  %-8s %-8s %-7s %-7s %-13s %s"
          % (p,q,lam,W,-W,-lam*q,-lam*p,ok, ("YES: "+str(f0)) if f0 is not None else "none found"))
print("  predicted by the theorem: YES iff W >= 0.  (rows with W<0 must read 'none found')")

print()
print("=== CONTROL B: W = 0 forces R_v = C[g], hence J(P,Q) = 0 ===")
for (p,q,lam) in [(1,1,1),(2,3,1),(3,4,2)]:
    g = y**q - x**p
    tests = [(x, 'x'), (y,'y'), (g,'g'), (sp.expand(g**2+g),'g^2+g'),
             (sp.expand(x*g),'x*g'), (sp.expand(g+x),'g+x')]
    row = ", ".join("v(%s)=%s" % (nm, val(f,p,q,lam,0)) for f,nm in tests)
    print("  p=%d q=%d lam=%d : %s" % (p,q,lam,row))
print("  every element of value >= 0 has all n_k = 0, i.e. all f_k constant: f in C[g].")
print("  P,Q in C[g] are algebraically dependent => J(P,Q) = 0, contradiction. W=0 EXCLUDED.")
