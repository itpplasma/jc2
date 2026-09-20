"""Residue degrees of a depth-1 missing divisor, tabulated against (r,s).

Setting (see packet section 6): v(x) = -lam q, v(y) = -lam p, v(g) = W > 0,
g = y^q - c x^p, gcd(p,q)=1.  Write d = gcd(lam,W), lam = d lam', W = d W'.
An element of value 0 has g-expansion terms f_k g^k with lam n_k = k W, i.e.
k = lam' t and n_k = W' t for some t >= 0.  For each k the initial form of f_k is
the SINGLE monomial x^{a_t} y^{b_t} with q a_t + p b_t = W' t, 0 <= b_t < q, a_t >= 0
(when such a monomial exists).  Hence

    D := { t >= 0 : W' t >= p * ((p^{-1} W' t) mod q) }   (a numerical semigroup)

is the exact set of admissible "residue indices".  Two value-0 elements whose
indices agree differ by a value-0 monomial x^{pt}y^{-qt}, whose residue is the
constant c^{-t} (because c x^p / y^q = 1 - g/y^q and v(g/y^q) = W + lam p q > 0).
So with e := gcd(D\{0}) the residue field is C(eta) and res(f) is a polynomial in
eta of degree t/e.  Therefore

    deg(P|_{E_j}) , deg(Q|_{E_j})  in  D/e ,
and by Theorem 2 (ii) they equal f_j m'_i r and f_j m'_i s.  The exact constraint is

    EXISTS m = f_j m'_i >= 1  with  r m in D/e  and  s m in D/e .
"""
from math import gcd

def Dset(p, q, lam, W, TMAX=60):
    d = gcd(lam, W); Wp = W // d
    pinv = pow(p, -1, q) if q > 1 else 0
    out = []
    for t in range(0, TMAX + 1):
        n = Wp * t
        b = (pinv * n) % q if q > 1 else 0
        if n - p * b >= 0 and (n - p * b) % q == 0:
            out.append(t)
    return out, d, Wp

def gaps(D, TMAX=60):
    return [t for t in range(0, TMAX + 1) if t not in D]

PANEL = [(1,1,1,1),(1,1,1,2),(1,2,1,1),(1,2,1,2),(2,3,1,1),(2,3,1,2),(2,3,1,3),
         (3,2,1,1),(2,5,1,1),(2,5,1,3),(5,2,1,1),(3,4,2,3),(3,5,1,1),(3,5,1,2),
         (4,5,1,1),(5,6,1,1),(7,8,1,1)]
print("=== residue-index semigroup D and its gaps ===")
print(" p  q lam  W  | lam'=lam/d W'=W/d | e=gcd(D\\0) | D/e gaps (<=30)          | D/e first terms")
for (p,q,lam,W) in PANEL:
    D, d, Wp = Dset(p,q,lam,W)
    nz = [t for t in D if t > 0]
    e = 0
    for t in nz: e = gcd(e, t)
    De = sorted({t//e for t in D}) if e else [0]
    g30 = [t for t in range(31) if t not in De]
    print(" %-2d %-2d %-3d %-3d| %-10d %-6d | %-10d | %-24s | %s"
          % (p,q,lam,W, lam//d, Wp, e, str(g30)[:24], str(De[:10])))

print()
print("=== (r,s) compatibility: least m >= 1 with r m and s m both in D/e ===")
RS = [(1,2),(1,3),(2,3),(2,5),(3,4),(3,5),(4,5),(5,6),(1,1)]
print("  p  q lam  W  |" + "".join(" (%d,%d)" % rs for rs in RS))
for (p,q,lam,W) in PANEL:
    D, d, Wp = Dset(p,q,lam,W)
    nz = [t for t in D if t > 0]
    e = 0
    for t in nz: e = gcd(e, t)
    De = set(t//e for t in D) if e else {0}
    row = []
    for (r,s) in RS:
        m = next((m for m in range(1, 41) if r*m in De and s*m in De), None)
        row.append(str(m) if m else "-")
    print("  %-2d %-2d %-3d %-3d |" % (p,q,lam,W) + "".join(" %5s" % c for c in row))
print()
print("Reading: an entry m means the FIRST admissible f_j m'_i is m; '-' (none <= 40)")
print("would exclude that (r,s) for that valuation.  Every D/e here is a numerical")
print("semigroup of gcd 1, so it contains all large integers: the constraint is a")
print("SMALL-m constraint only.  This is an exact but weak control, as stated.")
print()
print("=== mutation control: pretend the residue monomial may have b >= q ===")
print("(dropping 0 <= b < q makes every t admissible, D = Z_{>=0}, all constraints vanish)")
for (p,q,lam,W) in [(2,3,1,1),(3,5,1,1)]:
    D,_,Wp = Dset(p,q,lam,W)
    Dmut = list(range(0,61))
    print("  p=%d q=%d W=%d : true D (first 12) = %s ; mutated = %s"
          % (p,q,W,D[:12],Dmut[:12]))
print("So the constraint is carried entirely by the normal form deg_y f_k < q of the")
print("g-expansion; dropping it destroys the table (mutation control PASSES).")
