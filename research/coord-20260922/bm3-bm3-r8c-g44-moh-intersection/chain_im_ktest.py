"""Exact chain-level IM / k-test data for A0=(11,33), calibrated on F9 (7,21) and F22.

Engine A: lattice arithmetic on printed chain data.
Engine B: sympy expansion of the forced leading face after the root shift,
          reading the new start point directly from the Newton support.
Sources: [ALG]=arXiv:1708.07936v1 pp.25,27-29; GGHV22=arXiv:2204.14178v1 pp.3-5.
"""
from fractions import Fraction as Fr
import sympy as sp

# ---- printed section-6 / p.25 rows with sum a+b = 44 (all rows, [ALG] p.27-28)
LEN1 = [((7,35),(19,7,5)),((7,42),(13,7,6)),((8,28),(7,4,3)),((8,28),(11,4,7)),
        ((9,36),(17,9,4)),((11,33),(19,4,8)),((12,33),(11,3,8))]
LEN2 = [((8,32),),((8,40),),((9,27),),((9,36),),((10,40),),((10,40),),((12,30),),
        ((12,36),),((12,36),),((12,36),),((12,36),)]
LEN3 = [((12,36),)]
P25 = [(4,12),(5,20),(5,20),(5,20),(5,20),(5,20),(6,15),(6,15),(7,21),(7,21),(7,21),
       (8,24),(9,21),(9,24),(9,24),(9,24),(9,24),(6,18),(6,18),(6,24),(6,24),(8,24),(8,24),(8,24)]
allA0 = [r[0] for r in LEN1] + [r[0] for r in LEN2] + [r[0] for r in LEN3] + P25
print("rows with A0=(11,33):", [r for r in LEN1 if r[0]==(11,33)],
      "| other rows with a+b=44:", [a for a in allA0 if sum(a)==44 and a!=(11,33)])

def engineA(A0, A1):
    """A1=(a/l,b) on edge A0-A0'. Return direction, lattice A0' with multiplicity fit."""
    a, l, b = A1; X1 = Fr(a, l)
    dx, dy = Fr(A0[0]) - X1, Fr(A0[1] - b)
    r = dx / dy                           # x-step per unit y along the edge
    rho, sig = r.denominator, -r.numerator  # weight (rho,sig): rho*x+sig*y const
    cands = []
    for yp in range(0, b + 1):            # A0' below A1 (height yp<=b)
        xp = Fr(A0[0]) - r * (A0[1] - yp)
        if xp.denominator == 1 and xp >= 0:
            deg = Fr(A0[1] - yp, rho)     # degree of p in z^rho, per unit m
            if deg >= b and (deg*rho) == A0[1]-yp:   # root mult b fits
                cands.append(((int(xp), yp), deg))
    return (rho, sig), cands

for name, A0, A1 in [("F9", (7,21), (11,7,2)), ("G44", (11,33), (19,4,8))]:
    d, c = engineA(A0, A1)
    print(name, "direction(rho,sig)=", d, "A0' candidates (point, deg p in z^rho)=", c)

# ---- engine B: face polynomials (per unit m), shift at a root, read new start
x, y, X = sp.symbols('x y X', positive=True)
def new_start(face_xy, rho, sig, beta_pow_root):
    """face in x,y; substitute x=X^rho, y -> y + beta*X^sig (i.e. beta*x^(sig/rho))."""
    beta = sp.Symbol('beta')
    f = sp.expand(face_xy.subs(x, X**rho))
    g = sp.expand(f.subs(y, y + beta*X**sig))
    g = sp.rem(sp.Poly(g, beta), sp.Poly(beta**rho - beta_pow_root, beta))  # beta^rho = root
    g = sp.Poly(sp.expand(g.as_expr()*X**(40*rho)), y, X)
    ymin = min(m[0] for m in g.monoms())
    xs = [m[1] for m in g.monoms() if m[0]==ymin]
    assert len(set(xs))==1, xs
    return (Fr(xs[0]-40*rho, rho), ymin)
a1, a2, al = sp.symbols('a1 a2 al', nonzero=True)
# F9 face per m: x*(z^7-a1)^2*(z^7-a2), z^7=x^2 y^7  (GGHV22 p.4)
F9face = x*(x**2*y**7 - a1)**2*(x**2*y**7 - a2)
print("F9 major start:", new_start(F9face, 7, -2, a1), " minor start:", new_start(F9face, 7, -2, a2))
# G44 face per m: x^3 y (x y^4 - al)^8   (forced; cf. row8c-g44-original-frame-low s.1)
G44face = x**3*y*(x*y**4 - al)**8
print("G44 root start:", new_start(G44face, 4, -1, al))

# ---- IM (GGHV22 p.4 formula): IM = #major * (m*b) * (k/l)
def IM(nmaj, m, b, k, l): return nmaj * m * b * Fr(k, l)
print("IM F9 j=0 (m=2):", IM(7, 2, 2, 1, 7), " general 2(j+2): j=1 ->", IM(7, 3, 2, 1, 7))
print("IM G44 (m=2,b=8,k=1,l=4, 4 major roots):", IM(4, 2, 8, 1, 4))
# ---- Im arithmetic (GGHV22 p.5) with the printed deltas
Im_F9 = 1 - (Fr(-3)+1) - 7*(Fr(-9,7)+1)
print("Im F9 from printed deltas:", Im_F9)
print("G44 chain-level minor factors on the (4,-1) face: 0 (single factor); Im needs data below A0'=(3,1)")

# ---- k-test ([ALG] Prop 3.2 eq (3.17)/(3.18); Prop 6.1 p.29): 1=(m+n)b - m*(bl-a)/k
def ktest(a, l, b, mn=(2,3), K=None):
    K = K or range(1, 4*l+1)
    return [(k, mm) for k in K for mm in mn if (sum(mn)*b - Fr(mm*(b*l-a), k)) == 1]
print("k-test F22 (11/16,1), k in 1..4:", ktest(11,16,1,K=range(1,5)), "(printed: none)")
print("k-test F9 final (11/7,2):", ktest(11,7,2))
print("k-test G44 final (19/4,8):", ktest(19,4,8))
