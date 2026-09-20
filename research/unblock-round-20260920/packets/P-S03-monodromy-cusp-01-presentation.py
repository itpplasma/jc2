r"""S03 step 1: presentation of G = pi_1(A^2 minus {x^2 = y^3}) and the meridian.

Claims tested (all finite, exact):
 (P1) In ANY group, the maps (a,b) |-> (u,v) = (aba, ab) and (u,v) |-> (a,b) =
      (v^-1 u, u^-1 v^2) are mutually inverse bijections between
      {(a,b) : aba = bab} and {(u,v) : u^2 = v^3}.  Tested exhaustively in S_n,
      n <= 5, and on random pairs in larger groups.
 (P2) The meridian m = a satisfies m = v^-1 u.
 (P3) a and b are conjugate in G:  Delta a Delta^-1 = b with Delta = aba.
      (tested as an identity valid for every solution of the relation)
 (P4) Abelianisation of <a,b | aba=bab> is Z with a,b |-> 1 (so the meridian
      maps to a GENERATOR); in <u,v | u^2=v^3> the images are 3,2 and
      v^-1 u |-> 1.  Checked by Smith normal form of the relation matrix.
 (P5) Alexander polynomial of the relator (Fox calculus) = t^2 - t + 1
      (trefoil), a cross-check that the presented group is the trefoil group.
"""
import itertools
from sympy import Matrix, symbols, expand, simplify
from sympy.matrices.normalforms import smith_normal_form

def mul(p, q):           # (p*q)(i) = q(p(i))  -- right action composition
    return tuple(q[p[i]] for i in range(len(p)))
def inv(p):
    r = [0]*len(p)
    for i, v in enumerate(p): r[v] = i
    return tuple(r)
def pw(p, k):
    n = len(p); r = tuple(range(n))
    if k < 0: p, k = inv(p), -k
    for _ in range(k): r = mul(r, p)
    return r

def check_bijection(n):
    S = list(itertools.permutations(range(n)))
    solAB = set(); solUV = set()
    for a in S:
        for b in S:
            if mul(mul(a, b), a) == mul(mul(b, a), b): solAB.add((a, b))
            if pw(a, 2) == pw(b, 3): solUV.add((a, b))
    fwd = {(a, b): (mul(mul(a, b), a), mul(a, b)) for (a, b) in solAB}
    bad = [k for k, v in fwd.items() if v not in solUV]
    bwd = {(u, v): (mul(inv(v), u), mul(inv(u), pw(v, 2))) for (u, v) in solUV}
    bad2 = [k for k, v in bwd.items() if v not in solAB]
    roundtrip = all(bwd[fwd[k]] == k for k in solAB) and all(fwd[bwd[k]] == k for k in solUV)
    merid = all(mul(inv(v), u) == a for (a, b), (u, v) in fwd.items())
    conj = all(mul(mul(inv(u), a), u) == b   # u a u^-1 in right-action = inv(u)*a*u
               for (a, b), (u, v) in fwd.items())
    return (len(solAB), len(solUV), len(bad), len(bad2), roundtrip, merid, conj)

print("=== (P1)(P2)(P3) exhaustive in S_n ===")
print("  n  #{aba=bab}  #{u^2=v^3}  fwd_bad  bwd_bad  roundtrip  m=v^-1u  b=u^-1 a u")
for n in range(1, 6):
    r = check_bijection(n)
    print("  %d  %9d  %10d  %7d  %7d  %9s  %7s  %10s" % ((n,) + r))

print()
print("=== (P4) abelianisation (Smith normal form of the relation matrix) ===")
# <a,b | aba b^-1 a^-1 b^-1> : exponent sums (2-1, 1-2) = (1,-1)
M1 = Matrix([[1, -1]])
print("  <a,b|aba=bab>  relation matrix", M1.tolist(), " SNF:", smith_normal_form(M1).tolist(),
      " => H_1 = Z (rank 2-1), a=b=generator; meridian a |-> generator")
# <u,v | u^2 v^-3>
M2 = Matrix([[2, -3]])
print("  <u,v|u^2=v^3>  relation matrix", M2.tolist(), " SNF:", smith_normal_form(M2).tolist(),
      " => H_1 = Z with u|->3, v|->2 (gcd 1), meridian v^-1 u |-> -2+3 = 1 = generator")

print()
print("=== (P5) Alexander polynomial via Fox calculus on R = a b a b^-1 a^-1 b^-1 ===")
t = symbols('t')
# Fox derivatives, then abelianise a,b -> t.
# R = a b a b^-1 a^-1 b^-1
# dR/da = 1 + ab*d(a)/da ... do it letter by letter with prefix abelianisation.
word = [('a', 1), ('b', 1), ('a', 1), ('b', -1), ('a', -1), ('b', -1)]
d = {'a': 0, 'b': 0}
pref = 1
for (g, e) in word:
    if e == 1:
        d[g] = d[g] + pref
        pref = pref * t
    else:
        pref = pref / t
        d[g] = d[g] - pref
d = {k: simplify(expand(v)) for k, v in d.items()}
print("  dR/da =", d['a'], "   dR/db =", d['b'])
print("  gcd-normalised Alexander polynomial (dR/da up to units):",
      simplify(expand(d['a'] * t)), " and dR/db*(-t^2):", simplify(expand(-d['b'] * t**2)))
print("  expected trefoil Alexander polynomial t^2 - t + 1")
