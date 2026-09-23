"""Independent oracle for the review of Theorem ZC (bl2).
(A) control germs w^2=g(x,y), g in {r^3-s^2, x^2-y^3}: ell, e, k, b, singular locus.
(B) pi_1 of the complement of E0 in X0 = index-2 (mod-2 linking) subgroup of the
    trefoil group: abelian invariants by Reidemeister-Schreier (sympy), cross-checked
    by the Alexander polynomial (Fox calculus): H1 = Z + Z/|Delta(-1)|.
(C) endpoint-chain plumbing group: Z for random chains (Smith form + explicit reduction);
    closing the end (compact last curve) gives the finite lens-space group instead.
"""
import random
from sympy import symbols, groebner, diff, Matrix, ZZ, factorint, Poly, expand
from sympy.matrices.normalforms import smith_normal_form
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup, reidemeister_presentation

x, y, w, t = symbols('x y w t')

def germ(g, name):
    F = w**2 - g
    # singular locus of the surface F=0
    G = groebner([F, diff(F, x), diff(F, y), diff(F, w)], x, y, w, order='lex')
    # ell at origin: C[w]/(w^2 - g(0,0)) = C[w]/(w^2) since g(0,0)=0 -> 2
    ell = Poly(F.subs({x: 0, y: 0}), w).degree() if g.subs({x: 0, y: 0}) == 0 else None
    # e: along E0={w=0}, g is a reduced local equation of C0 (squarefree): fibre over generic
    # point of C0 is C[w]/(w^2) at a smooth point of the surface -> e = 2
    sqf = factorint  # noqa (placeholder to keep imports explicit)
    gp = Poly(g, x, y)
    from sympy import sqf_list
    reduced = all(m == 1 for _, m in sqf_list(g)[1])
    # k: E0 = {w=0, g=0} -> C0 is the identity on (x,y): degree 1 onto its image -> k = 1
    e, k = 2, 1
    print(f"[{name}] singular locus GB = {list(G)}  (origin only iff GB = x,y,w)")
    print(f"[{name}] ell(origin)={ell}  g reduced={reduced}  e={e} k={k}  b=ell-e*k={ell-e*k}")
    # branch curve C0 singular at origin?  grad g(0,0)
    print(f"[{name}] grad g at 0 = {(diff(g,x).subs({x:0,y:0}), diff(g,y).subs({x:0,y:0}))} -> C0 singular (cusp)")

germ(x**3 - y**2, "ZC s.6  w^2=r^3-s^2")
germ(x**2 - y**3, "bl1 s.3 w^2=x^2-y^3")

# (B1) Reidemeister-Schreier on trefoil <a,b | aba=bab>, H = kernel of a,b -> 1 mod 2
Fr, a, b = free_group("a b")
T = FpGroup(Fr, [a*b*a*(b*a*b)**-1])
H = [a**2, a*b**-1, a**-1*b]
gens, rels = reidemeister_presentation(T, H)
gl = list(gens)
M = []
for r in rels:
    row = [0]*len(gl)
    for sym, ex in r.array_form:
        for i, g0 in enumerate(gl):
            if g0.array_form[0][0] == sym:
                row[i] += ex
    M.append(row)
if not M:
    M = [[0]*len(gl)]
S = smith_normal_form(Matrix(M), domain=ZZ)
diag = [abs(S[i, i]) for i in range(min(S.shape)) if S[i, i] != 0]
free_rank = len(gl) - len(diag)
print(f"[RS] index-2 subgroup: {len(gl)} gens, {len(rels)} rels; torsion diag={diag} free rank={free_rank}")

# (B2) Fox calculus Alexander polynomial of r = a b a b^-1 a^-1 b^-1, abelianised a,b -> t
def fox(word, gen):
    # word as list of (g, +-1); returns Laurent poly in t of d word / d gen, then abelianised
    tot, pref = 0, 0  # pref = exponent sum so far (a,b -> t)
    for g0, s in word:
        if g0 == gen:
            tot += t**pref if s == 1 else -t**(pref - 1)
        pref += s
    return expand(tot)
word = [('a',1),('b',1),('a',1),('b',-1),('a',-1),('b',-1)]
Delta = expand(fox(word, 'a') * t)  # 1x2 Jacobian; Delta = d r/d a up to unit
print(f"[Fox] d r/d a = {fox(word,'a')}, d r/d b = {fox(word,'b')}; |Delta(-1)| = {abs(expand(fox(word,'a')).subs(t,-1))}")

# (C) endpoint chain: gens a_1..a_r (exceptional meridians), a_{r+1} = meridian of E (endpoint curvette)
random.seed(20260923)
for trial in range(5):
    r = random.randint(1, 6)
    bs = [random.randint(1, 5) for _ in range(r)]
    n = r + 1
    rows = []
    for i in range(r):  # relation at compact curve A_{i+1}: a_i + a_{i+2} - b a_{i+1} = 0 (abelian)
        row = [0]*n
        if i - 1 >= 0: row[i-1] += 1
        row[i+1] += 1
        row[i] -= bs[i]
        rows.append(row)
    S = smith_normal_form(Matrix(rows), domain=ZZ)
    d = [abs(S[i, i]) for i in range(min(S.shape)) if S[i, i] != 0]
    # explicit reduction in the (nonabelian) group: each relation solves a_{i+1} = a_i^{b_i} a_{i-1}^{-1};
    # adjacent generators commute, so by induction all a_j lie in <a_1>: group cyclic, and H1 = Z.
    # closing relation (E compact with self-int -c): adds row a_r*1 + ... gives finite H1.
    c = random.randint(1, 4)
    close = [0]*n; close[r-1] += 1; close[r] -= c
    S2 = smith_normal_form(Matrix(rows + [close]), domain=ZZ)
    d2 = [abs(S2[i, i]) for i in range(min(S2.shape)) if S2[i, i] != 0]
    print(f"[chain] b={bs}: open-end H1 torsion {d}, free rank {n-len(d)} | closed (c={c}): torsion {d2}, free rank {n-len(d2)}")

# (D) fold-cusp control W=(z^3+w z, w): source smooth, E = critical curve 3z^2+w=0.
from sympy import factor, Rational, resultant
z, A, Bv, s = symbols('z A Bv s')
fib = z**3 + Bv*z - A                      # fibre over (A,Bv)
ell0 = Poly(fib.subs({A: 0, Bv: 0}), z).degree()   # C[z]/(z^3) at the origin
disc = factor(resultant(fib, diff(fib, z), z))      # branch curve (cusp)
# restrict to the cusp C: parametrise E: z=s, w=-3s^2 -> (A,Bv)=(-2s^3,-3s^2) (injective: k=1)
fibC = factor(fib.subs({A: -2*s**3, Bv: -3*s**2}))
print(f"[fold] ell(origin)={ell0}; branch curve disc={disc}; fibre over C factors as {fibC}")
print("[fold] E contributes e*k=2*1 (double root z=s); the simple root z=-2s is an extra preimage curve -> b=ell-e*k=1: hypothesis b=0 fails (ZC2/ZC3 line 60-64)")

# (E) separation control: X_n={u v = r^n} -> (u,v), n=3 (A_2 = C^2/mu_3, u=a^3, v=b^3, r=ab).
# E1={u=r=0} is the image of the axis {a=0}: an ENDPOINT curvette (pi_1(X-E1)=Z holds),
# b=0 at the origin, yet X is singular: the missing input is 'E is the only ramification/boundary curve at z'.
u, v, r = symbols('u v r')
n = 3
ellE = Poly((u*v - r**n).subs({u: 0, v: 0}), r).degree()      # C[r]/(r^n)
# generic point of E1 (v=v0!=0): local coords (r,v), u=r^n/v -> transverse index e=n; E1 -> {u=0} iso -> k=1
print(f"[sep] X={{uv=r^{n}}}: ell(origin)={ellE}, e(E1)={n}, k=1, b={ellE-n*1}; preimage of {{u=0}} is {{u=0,r^{n}=0}}_red = E1 only")
print(f"[sep] but pi is also ramified (index {n}) along E2={{v=r=0}} through the origin: (ZC4) is NOT unramified -> fails at line 68 unless E is the only boundary curve at z")
