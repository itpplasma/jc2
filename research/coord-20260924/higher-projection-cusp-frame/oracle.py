"""Independent SymPy oracle for a concrete r=5 repeated-endpoint anchor.

This does not reuse the AA Hermite solve.  It checks the separate construction
q_base'=t*T_5' followed by a high-degree term vanishing to fourth order at
all four critical parameters.
"""
import sympy as S

t = S.symbols("t")
r = 5
p = S.chebyshevt(r, t).expand()
u4 = S.chebyshevu(r - 1, t).expand()
q_base = S.integrate(t * S.diff(p, t), t)
q = S.expand(q_base + u4**4 * t**3)
assert S.degree(q, t) == 19
assert S.rem(S.diff(q, t), S.diff(p, t), domain=S.QQ) == 0

cs = [S.cos(S.pi*i/r).expand(trig=True) for i in range(1, r)]
vals = [S.simplify(q.subs(t, c)) for c in cs]
xvals = [(-1)**i for i in range(1, r)]
for i in range(r - 1):
    assert S.simplify(S.diff(q, t).subs(t, cs[i])) == 0
    # The cubic odd coefficient after subtracting the even p-coordinate.
    k = S.diff(p, t, 2).subs(t, cs[i]) / 2
    l = S.diff(p, t, 3).subs(t, cs[i]) / 6
    q2 = S.diff(q, t, 2).subs(t, cs[i]) / 2
    q3 = S.diff(q, t, 3).subs(t, cs[i]) / 6
    assert S.simplify(q3 - q2*l/k) != 0
for i in range(r - 1):
    for j in range(i + 1, r - 1):
        if xvals[i] == xvals[j]:
            assert S.simplify(vals[i] - vals[j]) != 0

print("independent SymPy oracle: degree 19, p'|q', four A2 germs: PASS")
print("critical x-values:", xvals)
print("critical y-values:", vals)
