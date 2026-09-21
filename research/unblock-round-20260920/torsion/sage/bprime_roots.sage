# for each maximal-cusp sample (c = r-1), recover b = q'/p' and the root pattern of b' (the data on which X_b depends up to affine equivalence)
import glob
S.<xi> = QQ[]
for fn in sorted(glob.glob("curve_*.txt")):
    d = dict(l.split(" = ", 1) for l in open(fn).read().strip().split("\n") if " = " in l)
    p, q = S(d["p"]), S(d["q"]); r, s = p.degree(), q.degree()
    g = gcd(p.derivative(), q.derivative())
    if g.degree() != r - 1: continue
    b = q.derivative() // p.derivative(); bp = b.derivative()
    print(f"{fn[6:-4]:12s} (r,s)=({r},{s}) d={s-r} b={b}  b' factors: {bp.factor()}  distinct roots of b': {len(bp.roots(QQbar))}/{bp.degree()}")
