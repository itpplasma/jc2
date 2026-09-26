# Sanity check (not a proof input): a (4,6) special-infinity curve with I=1
# has N>=1 multibranch points. Two oracles for the total delta:
#  (A) gaps of the value semigroup <4,6,delta2>, delta2 = t-degree of the
#      Abhyankar-Moh reduction of q^2 - c p^3 (subtract leading monomials);
#  (B) cusp delta k (from local parametrization) + number of pairs t!=s with
#      equal image (solved exactly via resultants), counting ordinary nodes.
import sympy as sp
t, s = sp.symbols('t s')
def analyse(p, q):
    p, q = sp.Poly(p, t), sp.Poly(q, t)
    I = sp.degree(sp.gcd(p.diff(t), q.diff(t)), t)
    # oracle A: approximate-root style reduction to get delta2
    G = sp.Poly(q.as_expr()**2, t)
    gens = [4, 6]
    for _ in range(40):
        d = G.degree()
        if d % 2 == 1 or d <= 0:
            break
        # find monomial p^a q^b with 4a+6b=d, b<=1
        found = False
        for b in (0, 1):
            if (d - 6*b) % 4 == 0 and d - 6*b >= 0:
                a = (d - 6*b)//4
                M = sp.Poly(p.as_expr()**a * q.as_expr()**b, t)
                G = G - M * (G.LC() / M.LC()); found = True; break
        if not found: break
    d2 = G.degree()
    semi = set()
    for a in range(0, 30):
        for b in range(0, 20):
            for c in range(0, 20):
                v = 4*a + 6*b + d2*c
                if v < 200: semi.add(v)
    gaps = [n for n in range(1, 100) if n not in semi]
    # oracle B: double points
    f1 = sp.cancel((p.as_expr() - p.as_expr().subs(t, s))/(t - s))
    f2 = sp.cancel((q.as_expr() - q.as_expr().subs(t, s))/(t - s))
    R = sp.Poly(sp.resultant(f1, f2, s), t)
    return I, d2, len(gaps), R
p = t**4 - 2*t**2
q = t**6 + t**3
I, d2, dA, R = analyse(p, q)
print("p=", p, " q=", q)
print("I=deg gcd(p',q') =", I, " delta2 =", d2, " delta(oracle A: gaps) =", dA)
fac = sp.factor_list(R.as_expr())
print("resultant in t, factors:", [(sp.degree(f, t), m) for f, m in fac[1]])
# oracle B: for every root t0 of the resultant factors other than t (the cusp
# diagonal), find s0 != t0 with equal image numerically (40 digits), count pairs.
pts = []
for f, m in fac[1]:
    if sp.degree(f, t) == 1:
        continue
    for r0 in sp.Poly(f, t).nroots(n=40):
        pts.append(complex(r0))
pairs = set()
for a in pts:
    cands = sp.Poly(sp.cancel((p - p.subs(t, s))/(t - s)).subs(t, a), s).nroots(n=40)
    for b in cands:
        b = complex(b)
        if abs(complex(q.subs(t, a)) - complex(q.subs(t, b))) < 1e-8 and abs(a - b) > 1e-6:
            pairs.add(tuple(sorted([(round(a.real, 8), round(a.imag, 8)), (round(b.real, 8), round(b.imag, 8))])))
print("t-roots off the cusp:", len(pts), " unordered double-point pairs:", len(pairs))
images = set((round(complex(p.subs(t, complex(*u[0]))).real, 6), round(complex(p.subs(t, complex(*u[0]))).imag, 6)) for u in pairs)
print("distinct image points (by x):", len(images), " -> multibranch points N >= 1:", len(pairs) >= 1)
print("cusp at t=0: ord p' =", 1, ", ord q' =", 2, " -> (2,3) cusp, delta 1; oracle B total delta = 1 + pairs =", 1 + len(pairs))
