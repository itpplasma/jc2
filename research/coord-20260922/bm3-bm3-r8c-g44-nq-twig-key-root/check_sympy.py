# Engine 1 (sympy). Exponent pairs (i,j) mean u^i f^j. Poles: N 19i-4j, E3 5i-j,
# E2 i; lower face (4,-1): 4i-j; upper face (-2,1): j-2i. J=d_u A d_f B - d_f A d_u B.
from fractions import Fraction as Fr
import sympy as sp
u, f, al, be = sp.symbols('u f alpha beta', nonzero=True)
t = u*f**4
ok = True
def chk(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name); ok = ok and bool(cond)
J = lambda A, B: sp.expand(sp.diff(A, u)*sp.diff(B, f) - sp.diff(A, f)*sp.diff(B, u))
dot = lambda w, p: w[0]*p[0] + w[1]*p[1]
LO, UP = (4, -1), (-2, 1)
# A. N, E3, E2 lie in the open cone spanned by the two reviewed faces
for nm, w in [('N', (19, -4)), ('E3', (5, -1)), ('E2', (1, 0))]:
    a, b = sp.symbols('a b'); s = sp.solve([4*a-2*b-w[0], -a+b-w[1]], [a, b])
    chk(f'A {nm}={s[a]}*(4,-1)+{s[b]}*(-2,1), both >0', s[a] > 0 and s[b] > 0)
# B. vertex uniqueness in the region cut by the faces (P: value 22, Q: 33)
for nm, v, top in [('P', 22, (22, 66)), ('Q', 33, (33, 99))]:
    pts = [(i, j) for i in range(0, v+1) for j in range(0, 4*v) if 4*i-j <= v and j-2*i <= v]
    for wn, w in [('N', (19, -4)), ('E3', (5, -1)), ('E2', (1, 0))]:
        m = max(dot(w, p) for p in pts); arg = [p for p in pts if dot(w, p) == m]
        chk(f'B {nm} {wn}-pole {m} uniquely at {arg}', arg == [top])
# C. Jacobian case at interior w: J(u^22 f^66, u^a f^b) prop. u^33 f^99
a, b = 12, 34
c = sp.Poly(J(u**22*f**66, u**a*f**b), u, f).coeffs()
chk(f'C J(u^22f^66,u^12f^34)={c[0]}*u^33f^99, N,E3 poles {19*a-4*b},{5*a-b}',
    c == [-44] and (19*a-4*b, 5*a-b) == (92, 26))
chk('C kernel of J(u^22f^66,.) on monomials is the ray j=3i',
    all((sp.expand(J(u**22*f**66, u**i*f**j)) == 0) == (j == 3*i) for i in range(8) for j in range(25)))
# D. particular solution at the lower face: g=u^3 f (t-alpha)^8, F=u f h(t)
g = u**3*f*(t-al)**8
F = u*f*(-(t-al)*(11*t-13*al))/(52*al**2)
lhs = J(g**2, sp.expand(g*F)); K = sp.simplify(lhs/sp.expand(g**3))
chk(f'D J(g^2, gF) = K g^3 with K={K}', K.free_symbols == set() and K != 0)
H = sp.Poly(sp.expand(g*F), u, f)
sH = sorted(H.monoms()); chk(f'D supp(gF): {len(sH)} pts, ends {sH[0]},{sH[-1]}, all on 4i-j=14',
    sH[0] == (4, 2) and sH[-1] == (14, 42) and all(4*i-j == 14 for i, j in sH))
h = f*(f**2*u-be)
chk('E J(h^22, h^14)=0', J(h**22, h**14) == 0)
sh = sorted(sp.Poly(sp.expand(h**14), u, f).monoms())
chk(f'E supp(h^14) ends {sh[0]},{sh[-1]} on j-2i=14', sh[-1] == (14, 42) and all(j-2*i == 14 for i, j in sh))
# F. the M=14 pattern is convexly consistent: interior tops are (14,42)
supp = set(sH) | set(sh)
dirs = [(Fr(4)*(1-s)+Fr(-2)*s, Fr(-1)*(1-s)+Fr(1)*s) for s in [Fr(k, 40) for k in range(41)]]
good = True
for k, w in enumerate(dirs):
    m = max(dot(w, p) for p in supp); arg = sorted(p for p in supp if dot(w, p) == m)
    if 0 < k < 40: good &= arg == [(14, 42)]
    if k == 0: good &= arg == sH
    if k == 40: good &= arg == sh
chk('F M=14 pattern: (4,-1)-top=supp(gF), (-2,1)-top=supp(h^14), interior top (14,42)', good)
# G. admissible M and orders: rho_(4,-1) in {14} U 11Z, 14<11m<66
Ms = [14] + [11*m for m in range(2, 6)]
Nallowed = {92} | {7*k for k in range(1, 70) if 92 < 7*k < 462}
Eallowed = {26} | {2*k for k in range(1, 70) if 26 < 2*k < 132}
chk(f'G M={Ms}: N-poles {[7*M for M in Ms]}, E3-poles {[2*M for M in Ms]} inside K7-type windows',
    all(7*M in Nallowed and 2*M in Eallowed for M in Ms))
chk('G interior pattern beats (12,34) strictly on the open cone for every M',
    all(dot(w, (M, 3*M)) > dot(w, (12, 34)) for M in Ms for w in dirs[1:-1]))
# H. L0 monomial u^D with 4D<=M is N- and E3-dominated; Lemma L0 hypothesis void
chk('H 4D<=M => 19D<7M and 5D<2M', all(19*D < 7*M and 5*D < 2*M for M in Ms for D in range(0, M//4+1)))
chk('H Lemma L0 needs 19D>5*77=385 but D<=max(3*5,2*8)=16 gives 304', 19*16 < 385)
print('ALL PASS' if ok else 'SOME FAIL')
