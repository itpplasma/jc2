"""bn3 C42 checks. Route A: own Fraction-dict Laurent bracket + own Gaussian elimination
(generic weight-2 ansatz, random rational alpha). Route B: sympy symbolic alpha, closed-form
auxiliary from the ODE integral, verified by differentiation. Plus clause arithmetic."""
from fractions import Fraction as Fr
import random, sys
import sympy as sp

def mul(a, b):
    r = {}
    for (i, j), c in a.items():
        for (k, l), d in b.items():
            r[(i+k, j+l)] = r.get((i+k, j+l), 0) + c*d
    return {k: v for k, v in r.items() if v != 0}
def dX(a): return {(i-1, j): c*i for (i, j), c in a.items() if i != 0}
def dY(a): return {(i, j-1): c*j for (i, j), c in a.items() if j != 0}
def add(a, b, s=1):
    r = dict(a)
    for k, v in b.items(): r[k] = r.get(k, 0) + s*v
    return {k: v for k, v in r.items() if v != 0}
def br(a, b): return add(mul(dX(a), dY(b)), mul(dY(a), dX(b)), -1)
def powr(a, n):
    r = {(0, 0): Fr(1)}
    for _ in range(n): r = mul(r, a)
    return r

print("== clause arithmetic (GGHV Thm 2.20, both orientations) ==")
A0, A1, A2 = (Fr(12), Fr(30)), (Fr(16, 3), Fr(10)), (Fr(11, 6), Fr(3))
d = (A0[0]-A1[0], A0[1]-A1[1]); print("A0-A1 =", d, " ratio y/x =", d[1]/d[0], "-> normal (3,-1)")
print("A1 integral?", A1[0].denominator == 1, "-> (7) II.a impossible, (8) II.b, l1=lcm(3,1)=3, t=0")
for m in (2, 3):  # (2.5): A1 = (k0/m,0) + (mlam/m)(1/3,1)
    mlam = A1[1]*m; k0 = (A1[0]-mlam/m*Fr(1, 3))*m
    print(f"m={m}: m_lambda={mlam}, k0={k0}, m|m_lambda: {mlam % m == 0}, st=(k0,0)/m*... ={k0/m, 0}")
en = (2*A0[0], 2*A0[1]); w = 3*en[0]-en[1]; print("en_(3,-1)(P)=", en, " face line 3i-j =", w)
cands = [(Fr(w+j, 3), j) for j in range(0, 61) if (w+j) % 3 == 0 and Fr(w+j, 3)-j > 0]
print("face points with v_(1,-1)>0 (13):", cands, " (2.5) picks st=(4,0)")
print("deg q =", (en[1]-0)//3, "= m_lambda(P)=20 -> single-root face x^4 (x y^3-alpha)^20")
# swapped (X,Y)=(y,x): face Y^4 (X^3Y-alpha)^20, eta=(-1,3)
pts = [(3*k, 4+k) for k in range(21)]
print("eta weights:", set(-i+3*j for i, j in pts), " omega=(1,-3) values of endpoints:",
      pts[0][0]-3*pts[0][1], pts[-1][0]-3*pts[-1][1])
print("st_eta(P) ((1,-1)-max endpoint):", max(pts, key=lambda p: p[0]-p[1]), " normalized (30,12)")

print("== Route A: generic weight-2 ansatz F=sum f_j X^(3j-2)Y^j, j=0..12 ==")
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
for trial in range(3):
    al = Fr(random.randint(1, 97), random.randint(1, 97)) * random.choice([1, -1])
    ell = mul({(0, 4): Fr(1)}, powr({(3, 1): Fr(1), (0, 0): -al}, 20))
    J = 13; cols = [br({(3*j-2, j): Fr(1)}, ell) for j in range(J)]
    keys = sorted(set().union(*cols, ell))
    M = [[c.get(k, Fr(0)) for c in cols] + [ell.get(k, Fr(0))] for k in keys]
    # Gaussian elimination
    rows, piv, r = len(M), [], 0
    for c in range(J):
        p = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; inv = 1/M[r][c]; M[r] = [x*inv for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [x-f*y for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
    consistent = all(M[i][J] == 0 for i in range(r, rows))
    sol = {c: M[i][J] for i, c in enumerate(piv)}
    nz = [j for j, v in sol.items() if v != 0]
    top = max(nz); stF = (3*top-2, top)
    print(f"alpha={al}: eqs={rows}, rank={r}/{J} (kernel {J-r}), consistent={consistent}, "
          f"f_0={sol.get(0)}, support j={nz}, st(F)={stF}, ratio={Fr(stF[0],30)},{Fr(stF[1],12)}")

print("== Route B: sympy, symbolic alpha, closed form ==")
X, Y, a, t = sp.symbols('X Y alpha t')
phi = -sp.Rational(1, 4)/a**3 * t*(t-a)*(sp.Rational(9, 14)*t**2 - sp.Rational(3, 2)*a*t + a**2)
F = sp.expand(X**-2*phi.subs(t, X**3*Y)); L = Y**4*(X**3*Y-a)**20
lhs = sp.diff(F, X)*sp.diff(L, Y) - sp.diff(F, Y)*sp.diff(L, X)
print("[F,ell]-ell == 0:", sp.simplify(sp.expand(lhs - L)) == 0)
print("F polynomial:", all(e >= 0 for mon in sp.Poly(F, X, Y).monoms() for e in mon),
      " terms:", sp.Poly(F, X, Y).monoms())
g = t*(t-a)**5; ph = sp.Function('p')
print("ODE form 3phi'g-2phig'-g/4 == 0:", sp.expand(3*sp.diff(phi, t)*g-2*phi*sp.diff(g, t)-g/4) == 0)

print("== A vs B coefficient cross-check at alpha=12 ==")
al = Fr(12); ell = mul({(0, 4): Fr(1)}, powr({(3, 1): Fr(1), (0, 0): -al}, 20))
Bc = sp.Poly(F.subs(a, 12), X, Y)
FB = {mon: Fr(int(sp.fraction(c)[0]), int(sp.fraction(c)[1])) for mon, c in zip(Bc.monoms(), Bc.coeffs())}
print("B coefficients:", FB)
print("[F_B,ell]==ell in Route A arithmetic:", add(br(FB, ell), ell, -1) == {})
