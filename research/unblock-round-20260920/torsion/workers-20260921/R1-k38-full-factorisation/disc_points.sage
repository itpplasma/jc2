# disc_points.sage NAME "p(t)" "q(t)"   -- discriminant set of the x-projection and the braid <-> discriminant point map.
# Replays the geometric-basis construction of Sage's braid_monodromy (same functions, no braid computation) and
# assigns to every basis loop the discriminant point it encloses (winding number of the loop polygon = 1 for exactly
# one point, 0 for the others).  Prints Disc_y(F) factored over QQ, the exact/numeric discriminant points with the
# multiplicity of Disc_y F at each, and the parameter values t with p(t) = x_i on the curve.
import sys
from sage.schemes.curves.zariski_vankampen import fieldI, discrim, corrected_voronoi_diagram, voronoi_cells, geometric_basis
name = sys.argv[1]
S.<t> = QQ[]; p = S(sys.argv[2]); q = S(sys.argv[3])
T.<tt,x,y> = QQ[]; Fxy = (p(tt) - x).resultant(q(tt) - y, tt)
R.<X,Y> = QQ[]; F = R(Fxy(0, X, Y))
D = F.discriminant(Y); Dx = D.univariate_polynomial() if D.parent() is not QQ['X'] else D
print(f"== {name}: Disc_y F has degree {Dx.degree()} in x; factorization over QQ: {Dx.factor()}")
Fi = fieldI(QQ); f = F.change_ring(Fi)
glist = tuple(fc[0] for fc in f.factor()); assert len(glist) == 1
disc = discrim(glist)
print(f"   distinct discriminant points: {len(disc)}")
V = corrected_voronoi_diagram(tuple(disc)); G, E, pp, EC, DG, VR = voronoi_cells(V, vertical_lines=frozenset())
gb, vd = geometric_basis(G, E, EC, pp, DG, vertical_regions=VR)
def winding(poly, z):   # winding number of the closed polygon (list of (a,b)) around the complex point z
    import cmath
    tot = 0.0; zc = complex(z)
    for a, b in zip(poly, poly[1:] + poly[:1]):
        u = complex(float(a[0]), float(a[1])) - zc; v = complex(float(b[0]), float(b[1])) - zc
        tot += cmath.phase(v / u)
    return round(tot / (2 * cmath.pi))
print(f"   base point of the geometric basis: {pp}")
for i, path in enumerate(gb):
    poly = [tuple(v.vector()) for v in path]
    w = [winding(poly, z) for z in disc]
    assert sum(abs(a) for a in w) == 1, w
    k = [j for j in range(len(disc)) if w[j] != 0][0]
    z = disc[k]; zq = QQbar(z); mp = zq.minpoly(); mult = 0; Dz = Dx
    while Dz(zq) == 0: Dz = Dz // Dz.parent()(mp) if mp.degree() == 1 else Dz // mp(Dz.parent().gen()); mult += 1
    # multiplicity of Disc_y F at z: exact via minpoly division
    roots_t = [r for r in (p - zq).roots(QQbar, multiplicities=False)]
    crit = [r for r in roots_t if p.derivative()(r) == 0 or q.derivative()(r) == 0]
    fib = F(zq, Y).univariate_polynomial().roots(QQbar); tpts = [(r, q(r)) for r in roots_t]
    print(f"   fibre over x_{i+1}: y-roots (value, mult) {[(complex(a), m) for a, m in fib]}; parameter points (t, q(t)) {[(complex(a), complex(b)) for a, b in tpts]}")
    print(f"   braid {i+1} <-> discriminant point x = {zq} ~ {complex(zq):.6f}, minpoly {mp}, mult of Disc_y F: {mult}, winding {w}; critical t over it: {[(r, complex(r)) for r in crit]}")
