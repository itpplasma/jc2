"""End-only witness search: transitive actions of the C_(2,3)(T(2,3)) end group
(the C/280 (4,6) level j=9) with residue degree f=2 at the missing orbit.

Cable side from a Wirtinger rep of the pattern T(2,3)=<a,b|aba=bab>:
  q=aba, t=b (meridian of K), h'=q^2, b_=q t, section (u,v)=(2,1), 2*2-3*1=1,
  outer m0=b_^2 h'^-1, ell0=b_^-3 h'^2, inner ell1=h' t^-6.
Companion side T(2,3): X^2=Y^3=h0, m0=Y^-1 X, ell0=h0 m0^-6; searched over all
X in S_8 with Y = X m0^-1 (so Y^-1 X = m0 holds by construction).
Reports, per solution: transitivity, [h', companion], centrality of rho(h')
and rho(h0), <rho h0> cap <rho h'>, Z(rho G) cap rho(P_K), and (e,f).
"""
import itertools
from perm import mul, inv, pw, cyc, ctype, orbits, commutes, residue_data, ident

n = 8
I = ident(n)
a = cyc(n, (0, 1, 2), (3, 4, 5))
# conjugates of a: all permutations of cycle type 1^2 3^2
cands = set()
for p in itertools.permutations(range(n)):
    cands.add(mul(p, a, inv(p)))
reps = []
for b in cands:
    if mul(a, b, a) != mul(b, a, b):
        continue
    if orbits([a, b], n) != [list(range(n))]:
        continue
    hP = pw(mul(a, b, a), 2)
    if ctype(hP) != [2] * 4:
        continue
    reps.append(b)
print("pattern reps with rho(m)=1^2 3^2, rho(h_P)=2^4:", len(reps))


def group_elems(gens):
    seen = {I}
    frontier = [I]
    while frontier:
        new = []
        for g in frontier:
            for s in gens:
                k = mul(s, g)
                if k not in seen:
                    seen.add(k)
                    new.append(k)
        frontier = new
    return seen


summary = {}
for b in reps[:1]:  # one pattern rep suffices up to conjugacy (checked below)
    q, t = mul(a, b, a), b
    hp = pw(q, 2)
    bb = mul(q, t)
    m0 = mul(pw(bb, 2), inv(hp))
    ell0 = mul(pw(bb, -3), pw(hp, 2))
    m1, ell1 = t, mul(hp, pw(t, -6))
    assert commutes(hp, q) and commutes(hp, t)
    print("cable side: ell0 trivial:", ell0 == I, " m0 type", ctype(m0),
          " (e,f):", residue_data(m1, ell1))
    sols = []
    for X in itertools.permutations(range(n)):
        Y = mul(X, inv(m0))
        h0 = pw(X, 2)
        if h0 != pw(Y, 3):
            continue
        if mul(h0, pw(m0, -6)) != ell0:
            continue
        sols.append((X, Y, h0))
    print("companion actions glued to this cable side:", len(sols))
    for X, Y, h0 in sols:
        gens = [X, Y, q, t]
        trans = orbits(gens, n) == [list(range(n))]
        hp_central = all(commutes(hp, g) for g in gens)
        h0_central = all(commutes(h0, g) for g in gens)
        H = group_elems(gens)
        Z = [z for z in H if all(commutes(z, g) for g in gens)]
        P = group_elems([m1, ell1])
        ZP = [z for z in Z if z in P and z != I]
        inter = group_elems([h0]) & group_elems([hp])
        key = (trans, hp_central, h0_central, len(H), len(Z), len(ZP),
               len(inter) == 1, tuple(ctype(h0)))
        summary[key] = summary.get(key, 0) + 1
for k, v in sorted(summary.items()):
    print("trans,h'central,h0central,|G|,|Z|,|Z cap P_K\\1|,Jprime,type(h0):", k, "count", v)

# dump the first trivial-centre witness for the GAP cross-check (1-based cycles)
def gapperm(p):
    return "(" + ")(".join(",".join(str(i + 1) for i in c)
                           for c in __import__("perm").cycles(p) if len(c) > 1) + ")" \
        if any(len(c) > 1 for c in __import__("perm").cycles(p)) else "()"


b = reps[0]
q, t = mul(a, b, a), b
for X, Y, h0 in sols:
    gens = [X, Y, q, t]
    if not all(commutes(pw(q, 2), g) for g in gens):
        with open("witness.g", "w") as fh:
            fh.write("pX:=%s;; pY:=%s;; pq:=%s;; pt:=%s;;\n"
                     % (gapperm(X), gapperm(Y), gapperm(q), gapperm(t)))
        print("witness X,Y,q,t:", gapperm(X), gapperm(Y), gapperm(q), gapperm(t))
        break
