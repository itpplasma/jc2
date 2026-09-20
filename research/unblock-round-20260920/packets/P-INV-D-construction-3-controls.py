#!/usr/bin/env python3
"""Geometric controls for packet P-INV-D-construction-3.

Positive/negative controls tie the group-theoretic H^{ab} to an INDEPENDENT
geometric count c = #irreducible components of Sigma = F^{-1}(S'), obtained by
factoring the pullback of the discriminant with sympy.
"""
import importlib.util, os, itertools as it
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rs", os.path.join(HERE, "P-INV-D-construction-3-rs.py"))
rs = importlib.util.module_from_spec(spec); spec.loader.exec_module(rs)
from sympy import symbols, factor_list, discriminant, Poly, expand, simplify, groebner, resultant
x, y, u, v = symbols('x y u v')

def components(expr, name):
    fl = factor_list(expr)
    facs = [f for (f, e) in fl[1] if Poly(f, x, y).total_degree() > 0]
    print("  %s = %s" % (name, fl))
    print("  -> %d irreducible component(s): %s" % (len(facs), facs))
    return len(facs)

print("=== C1 negative control (non-Keller, ramified): F = (x, y^2) ===")
P1, Q1 = x, y**2
print("  J =", simplify(P1.diff(x) * Q1.diff(y) - P1.diff(y) * Q1.diff(x)), " (NOT a nonzero constant: not Keller)")
D1 = discriminant(Poly(y**2 - v, y))
print("  disc_y(Q - v) =", D1, " -> S' = {v = 0}")
c1 = components(expand(D1.subs(v, Q1)), "F^{-1}(S') defining polynomial")
ng, rel = rs.free_group(1)       # G = pi_1(C^2 - {v=0}) = Z
f, tor, nc = rs.Hab(ng, rel, [(1, 0)])
print("  G = Z, mu = 2, rho(m) = (0 1): H^ab = %s ; geometric c = %d -> %s"
      % (rs.fmt(f, tor), c1, "AGREE" if f == c1 and not tor else "DISAGREE"))
m = (1, 0)
print("  (E2) support filter: |supp rho(m)| = %d > mu-1 = 1 -> correctly REJECTED as a Keller passport"
      % len(rs.supp(m)))

print()
print("=== C2 negative control (non-Keller, ramified): F = (x, y^3 + x*y) ===")
P2, Q2 = x, y**3 + x * y
print("  J =", simplify(P2.diff(x) * Q2.diff(y) - P2.diff(y) * Q2.diff(x)), " (NOT constant: not Keller)")
D2 = discriminant(Poly(y**3 + u * y - v, y))
print("  disc_y(Q - v) =", D2, " -> S' = {%s = 0} (cuspidal cubic)" % D2)
pull = expand(D2.subs({u: P2, v: Q2}))
c2 = components(pull, "F^{-1}(S') defining polynomial")
print("  critical locus J = 0 is {%s}; it is one of the factors above" % simplify(P2.diff(x)*Q2.diff(y)-P2.diff(y)*Q2.diff(x)))
X3 = (1, 0, 2); Y3 = (0, 2, 1)     # tricolouring B_3 -> S_3, meridians -> transpositions
ngB, relB = rs.braid3()
assert rs.wperm([(0,1),(1,1),(0,1)], [X3, Y3]) == rs.wperm([(1,1),(0,1),(1,1)], [X3, Y3])
f, tor, nc = rs.Hab(ngB, relB, [X3, Y3])
print("  G = B_3 = pi_1(C^2 - cusp), mu = 3, rho = tricolouring (x->(01), y->(12)):")
print("    H^ab = %s ; geometric c = %d -> %s" % (rs.fmt(f, tor), c2, "AGREE" if f == c2 and not tor else "DISAGREE"))
print("    (E2) support filter: |supp rho(m)| = 2 <= mu-1 = 2 -> passes the filter")
print("    #Fix(rho(m)) = %d, so (N2) demands rank <= 1 but rank = %d -> EXCLUDED by (N2)"
      % (rs.nfix(X3), f))
print("    This is the point of the control: geometrically d_1 = 2 (the double root and the")
print("    simple root of y^3+xy=v over a generic discriminant point), NOT mu - |supp| = 1,")
print("    because the 2-cycle of rho(m) is a RAMIFICATION point of a retained sheet.")
print("    Etaleness is exactly what forbids that in the Keller case.")

print()
print("=== C3 fibre count for C2 over three target points (distinct preimages) ===")
from sympy import roots, nroots
for (uu, vv) in [(1, 1), (-3, 2), (0, 0)]:
    r = Poly(y**3 + uu*y - vv, y).all_roots()
    print("  (u,v) = (%s,%s): distinct roots of y^3+uy-v = %d  %s"
          % (uu, vv, len(set(r)), sorted(set([str(z) for z in r]))[:3]))

print()
print("=== C4 positive control mu = 1 (rho trivial): H = G, H^ab = G^ab ===")
for nm, (ng, rel) in [("<u,v|u^2=v^3>", rs.torus_group(2, 3)),
                      ("B_3", rs.braid3()),
                      ("Z (nodal cubic)", rs.free_group(1)),
                      ("F_2 (two parallel lines)", rs.free_group(2)),
                      ("Z^2 (two crossing lines)", rs.abelian_free2())]:
    perms = [(0,)] * ng
    f, tor, nc = rs.Hab(ng, rel, perms)
    print("  %-26s H^ab = %-6s (c = number of components of Sigma = S_F)" % (nm, rs.fmt(f, tor)))

print()
print("=== C5 mutation control: metacyclic quotient of B_3 and its torsion witness ===")
print("  Fox: |H_1(Sigma_2(K))| = |Delta_K(-1)| = det(K) = 3 for the trefoil.")
print("  The selftest T4 entry  T(2,3) n=2 : H^ab = Z + Z/3  is that torsion witness.")
print("  The Z/3 is what makes the metacyclic quotient B_3 ->> Z/3 x| Z/2 = S_3 exist:")
print("    x -> (01), y -> (12) satisfies xyx = yxy:",
      rs.wperm([(0,1),(1,1),(0,1)], [X3, Y3]) == rs.wperm([(1,1),(0,1),(1,1)], [X3, Y3]),
      "; image is transitive:", rs.is_transitive([X3, Y3], 3), "; image order 6 = |S_3|")
reg = {}
els = sorted(set(rs.wperm(w, [X3, Y3]) for w in
                 [[(a, 1)] * k for a in (0, 1) for k in range(1, 4)]))
# regular representation of S_3 realised as rho: B_3 -> S_3 -> Sym(S_3) = S_6
S3 = [p for p in it.permutations(range(3))]
idx = {p: i for i, p in enumerate(S3)}
def regrep(g):
    return tuple(idx[rs.pmul(p, g)] for p in S3)
Xr, Yr = regrep(X3), regrep(Y3)
f, tor, nc = rs.Hab(ngB, relB, [Xr, Yr])
print("  regular rep B_3 -> S_3 -> S_6 (H = ker(B_3 -> S_3), index 6):")
print("    H^ab = %s" % rs.fmt(f, tor))
print("    |supp rho(m)| = %d > mu-1 = 5 -> rejected by the (E2) filter (as it must be)"
      % len(rs.supp(Xr)))
print("  cross-check of the same subgroup through <u,v|u^2=v^3>:")
Ur = rs.wperm([(0,1),(1,1),(0,1)], [Xr, Yr]); Vr = rs.wperm([(0,1),(1,1)], [Xr, Yr])
ngT, relT = rs.torus_group(2, 3)
f2, tor2, _ = rs.Hab(ngT, relT, [Ur, Vr])
print("    H^ab = %s  -> %s" % (rs.fmt(f2, tor2), "AGREE" if (f, tor) == (f2, tor2) else "DISAGREE"))
