"""Route 1 (sympy): generic truncated germ G=(gamma1+t*A, gamma2+t*B), degree<=N.
Hypothesis H: coefficients of t^0 w^j and t^1 w^j of J=det D_(t,w)G vanish (J in (t^2)),
for every w coefficient of the exact polynomial germ.
Claim: e00 := [t^2 w^0] J lies in the radical of H (so J/t^2 vanishes at q0).
Checked by Groebner basis of H + (1 - z*e00) == (1).
Cases: cusp gamma=(w^2,w^3); line-fold gamma=(w^2,0); line-cubic gamma=(w^3,0);
calibration: immersion gamma=(w,0) and nodal-branch gamma=(w^2-1? no) (w, w^2): expect NOT (1)."""
import sys, itertools, sympy as sp
t, w, z = sp.symbols('t w z')
N = int(sys.argv[1]) if len(sys.argv) > 1 else 4

def run(name, g1, g2):
    a = {}; b = {}
    A = 0; B = 0
    for i in range(1, N + 1):
        for j in range(0, N + 1 - i):
            a[i, j] = sp.Symbol(f'a{i}{j}'); b[i, j] = sp.Symbol(f'b{i}{j}')
            A += a[i, j] * t**i * w**j; B += b[i, j] * t**i * w**j
    u = g1 + A; v = g2 + B
    J = sp.expand(sp.diff(u, t) * sp.diff(v, w) - sp.diff(u, w) * sp.diff(v, t))
    P = sp.Poly(J, t, w)
    eqs = []
    # All low-t coefficients: total-degree truncation loses constraints
    # (e.g. the w^4 term in the fold calibration at N=4).
    for (i, j), coefficient in P.terms():
        if i < 2:
            eqs.append(coefficient)
    e00 = P.coeff_monomial(t**2)
    vars_ = sorted(set().union(*[e.free_symbols for e in eqs + [e00]]), key=str)
    Gb = sp.groebner(eqs + [1 - z * e00], *vars_, z, order='grevlex')
    res = (list(Gb.exprs) == [1])
    print(f'{name}: N={N} #eqs={len(eqs)} e00={e00}  radical-membership(J/t^2 vanishes at q0): {res}')
    return res

r = [run('cusp (w^2,w^3)', w**2, w**3),
     run('line fold (w^2,0)', w**2, 0),
     run('line cubic (w^3,0)', w**3, 0),
     run('CALIB immersion (w,0)', w, 0),
     run('CALIB immersion (w,w^2)', w, w**2)]
print('expected [True, True, True, False, False]; got', r)
sys.exit(0 if r == [True, True, True, False, False] else 1)
