# Reviewer oracle (independent of pi1.sage and zvk_indep.py): braid monodromy of W = C u D
# projected to the Y-axis (curves monic in x: C: x^3 = y^2, D: x^3 = ...), generic fibre = 6 points.
# Exact discriminant via sympy, numeric root tracking with adaptive steps, own Hurwitz action.
# Usage: python3 yproj.py CASE out.g ; CASE in V (D=C+(0,1)), L (D: y^2=x^3-3x-2), T (D=C+(1,2)... translate x by 1,y by 2)
import sys, numpy as np, sympy as sp
X, U = sp.symbols('X U')
case = sys.argv[1]
fC = X**3 - U**2
if case == "V":   fD = X**3 - (U - 1)**2
elif case == "L": fD = X**3 - 3*X - 2 - U**2
elif case == "T": fD = (X - 1)**3 - (U - 2)**2      # generic translate (b=0,c=0), control
else: raise SystemExit("case")
facs = [sp.Poly(fC, X), sp.Poly(fD, X)]
tot = sp.Poly(sp.expand(fC*fD), X)
disc = sp.Poly(sp.discriminant(tot.as_expr(), X), U)
sq = sp.Poly(sp.quo(disc.as_expr(), sp.gcd(disc.as_expr(), sp.diff(disc.as_expr(), U))), U)
D = [complex(r) for r in sp.Poly(sq, U).nroots(n=30)]
print("disc pts", np.round(D, 6))
cf = [[sp.lambdify(U, c, 'numpy') for c in f.all_coeffs()] for f in facs]
ROT = np.exp(0.41j)
DBG = len(sys.argv) > 3
def roots(u):
    rs, lab = [], []
    for j, f in enumerate(cf):
        r = np.roots([complex(c(u)) if callable(c) else complex(c) for c in f])
        rs += list(r); lab += [j]*len(r)
    return np.array(rs), lab
def track(path):
    # path: list of u values (dense); returns list of crossings (i, sign) on positions, and final perm
    cur, lab = roots(path[0]); crossings = []
    order = list(np.argsort((cur*ROT).real))
    k = 0; ucur = path[0]
    for unext in path[1:]:
        todo = [unext]
        while todo:
            ut = todo[-1]
            new, _ = roots(ut)
            # match
            sep = min(abs(cur[i]-cur[j]) for i in range(len(cur)) for j in range(i))
            idx = [int(np.argmin(abs(new - c))) for c in cur]
            mv = max(abs(new[idx[i]] - cur[i]) for i in range(len(cur)))
            if len(set(idx)) < len(cur) or mv > 0.2*sep:
                todo.append((ucur + ut)/2); continue
            nxt = new[idx]
            # crossing detection: order by rotated real part
            neword = list(np.argsort((nxt*ROT).real))
            if neword != order:
                # require single adjacent swap
                diff = [p for p in range(len(order)) if order[p] != neword[p]]
                if len(diff) != 2 or diff[1] != diff[0]+1 or order[diff[0]] != neword[diff[1]]:
                    todo.append((ucur + ut)/2); continue
                p = diff[0]; a, b = order[p], order[p+1]      # a left, b right before
                # at crossing, which one is lower (closer to base at -i inf) in rotated coords
                ia = ((cur[a]+nxt[a])/2*ROT).imag; ib = ((cur[b]+nxt[b])/2*ROT).imag
                crossings.append((p, +1 if ia < ib else -1))
                if DBG: print('   cr', p, round(ut.real,4), round(ut.imag,4), round(ia-ib,5), round(sep,5))
                order = neword
            cur = nxt; ucur = ut; todo.pop()
    return crossings, cur
def act(word_of, cr):
    # transport generator words through crossings; words as lists of (gen, +-1)
    return word_of
def subst(w, p, s):
    # s=+1: x_p -> x_p x_{p+1} x_p^-1, x_{p+1} -> x_p ; s=-1 the inverse substitution
    out = []
    for (g, e) in w:
        if g == p:
            img = [(p,1),(p+1,1),(p,-1)] if s == 1 else [(p+1,1)]
        elif g == p+1:
            img = [(p,1)] if s == 1 else [(p+1,-1),(p,1),(p+1,1)]
        else: img = [(g,1)]
        if e == -1: img = [(h, -f) for (h, f) in reversed(img)]
        out += img
    red = []
    for t in out:
        if red and red[-1][0] == t[0] and red[-1][1] == -t[1]: red.pop()
        else: red.append(t)
    return red
u0 = complex(-0.731, -1.377) if case != "T" else complex(0.913, -1.871)
r0, lab0 = roots(u0); ord0 = list(np.argsort((r0*ROT).real))
n = len(r0)
mind = min(abs(a-b) for a in D for b in D if a != b)
rels = []
for dp in D:
    r = 0.3*mind
    v = dp - u0; e = v/abs(v); start = dp - r*e
    for q in D:   # stem must avoid other points
        if q != dp:
            t = ((q-u0)*np.conj(v)).real/abs(v)**2
            if 0 < t < 1 and abs((q-u0) - t*v) < 0.05: raise SystemExit("bad base point")
    N = 4000
    seg = [u0 + (start-u0)*k/N for k in range(N+1)]
    circ = [dp - r*e*np.exp(2j*np.pi*k/N) for k in range(1, N+1)]
    path = seg + circ + seg[::-1][1:]
    cr, fin = track(path)
    assert max(min(abs(fin - z)) for z in r0) < 1e-6, "lasso did not close"
    print("pt", np.round(dp, 4), "braid", "".join(("s%d" % (p+1)) + ("" if s > 0 else "'") for p, s in cr))
    for j in range(n):
        w = [(j, 1)]
        for (p, s) in cr: w = subst(w, p, s)
        rels.append(w + [(j, -1)])
def gw(w):
    red = []
    for t in w:
        if red and red[-1][0] == t[0] and red[-1][1] == -t[1]: red.pop()
        else: red.append(t)
    return "*".join("g%d%s" % (g+1, "" if e > 0 else "^-1") for g, e in red) or "One(F)"
mem = [[p for p in range(n) if lab0[ord0[p]] == j] for j in (0, 1)]
with open(sys.argv[2], "w") as f:
    f.write("F:=FreeGroup(%d,\"g\");; " % n + " ".join("g%d:=F.%d;;" % (i+1, i+1) for i in range(n)) + "\n")
    f.write("G:=F/[%s];;\n" % ",".join(gw(w) for w in rels if gw(w) != "One(F)"))
    f.write("mC:=[%s];; mD:=[%s];;\n" % (",".join("g%d" % (p+1) for p in mem[0]), ",".join("g%d" % (p+1) for p in mem[1])))
print("meridians C", mem[0], "D", mem[1])
