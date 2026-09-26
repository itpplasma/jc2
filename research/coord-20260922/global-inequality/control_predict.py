# Numerical control for research/coord-20260922/global-inequality/proof.md, Section 6.
# PREDICTION side: uses only the formulas of genus-drop-attack/proof.md
# (B), (RH), (D2) G_p = r - d + e(m-1), (D3), (D5) and Sections 3-4 of proof.md.
# The oracle side is control_oracle.sage (Singular genus/milnor on the actual curve S).
#
# Data: S = image of nu(s) = (U(s), V(s)), obtained from the cusp (s^2, s^3) by the
# target automorphisms (u,v)->(u,v+u), (u,v)->(u+v^2,v), (u,v)->(u,v+u).
# Hypothetical Keller data: s=1 missing curve Z = A^1 -> S birational, ramification m,
# mu = m+1, no excess, cyclic local model w^m = h at every point of Z.
import json, sys
import sympy as sp
from math import gcd

s = sp.symbols('s')
U = sp.expand(s**6 + 2*s**5 + s**4 + s**2)
V = sp.expand(U + s**3 + s**2)
DIRS = {'u': (1, 0), 'v': (0, 1), 'w=u+2v': (1, 2)}

def direction_data(a, b, m):
    W = sp.expand(a*U + b*V)
    zeta = sp.degree(W, s)
    dW = sp.diff(W, s)
    pts = []   # (minimal polynomial of the critical parameter, e, critical-value minpoly)
    for fac, mult in sp.factor_list(dW)[1]:
        # e = ord of W - W(s0) at s0 = 1 + ord of W' at s0
        e = 1 + mult
        # critical value(s): resultant of W - t and fac
        t = sp.symbols('t')
        cv = sp.factor_list(sp.resultant(W - t, fac, s))[1]
        assert len(cv) == 1 and cv[0][1] == 1, 'critical values not simple'
        pts.append((sp.Poly(fac, s).degree(), e, sp.Poly(cv[0][0], t)))
    return W, zeta, pts

def run(m):
    mu, S_count = m + 1, 1
    out, ok = {'m': m, 'mu': mu, 'dirs': {}}, True
    # (B): mu - 1 = sum m_i + excess
    ok &= (mu - 1 == m + 0)
    for name, (a, b) in DIRS.items():
        W, zeta, pts = direction_data(a, b, m)
        # smallest admissible pole count n in [1, mu] with integral genus (free coarse datum)
        n = next(k for k in range(1, mu + 1) if (-mu - k + (m - 1)*zeta) % 2 == 0)
        num = -mu - n + (m - 1)*zeta + 2              # (RH): 2g = num
        if num % 2 or num < 0:
            out['dirs'][name] = 'RH parity/sign fails'; ok = False; continue
        g = num // 2
        # every special point: r = gcd(m,e) (cyclic model w^m = t^e), d = m
        rows, sumG, sumr1, sum_lambda, sum_e1 = [], 0, 0, 0, 0
        for deg_cp, e, cvpoly in pts:
            # each irreducible factor contributes deg_cp points, one per critical value
            r = gcd(m, e); d = m
            G = r - d + e*(m - 1)
            assert G % 2 == 0
            drop = G // 2      # one special point per critical value (values simple)
            rows.append({'num_values': deg_cp, 'e': e, 'r': r, 'G': G, 'drop_per_value': drop,
                         'value_poly': str(cvpoly.as_expr())})
            sumG += deg_cp*G; sumr1 += deg_cp*(r - 1)
            sum_lambda += deg_cp*(e*m - d); sum_e1 += deg_cp*(e - 1)
            ok &= (drop <= g)                          # g_c >= 0
        ok &= (sum_e1 == zeta - 1)                     # Riemann-Hurwitz for W o nu
        D5 = (sumG == 2*g - 1 + S_count + n + sumr1)
        suzuki = (sum_lambda == 1 - (mu - m*zeta))     # sum lambda_c = 1 - chi(F_gen)
        # Deligne slack (Thm 3.1(c)): sum (G - r + c) = 2g - 1 + s + n  (c_p = 1 here)
        deligne = (sumG - sumr1 == 2*g - 1 + S_count + n) and (2*g - 1 + S_count + n >= 2*g)
        # Hodge-adjunction for Zbar (Thm 3.1(d)): need (zeta+eta-2)/m < 2 zeta eta / mu
        eta = zeta     # both coordinates of S have degree 6 here
        hodge = mu*(zeta + eta - 2) < 2*m*zeta*eta
        # slope inequality (S): s + n + c_inf + sum k_p <= 4g+6 (t_fin = 0 since all g_c >= 1).
        # The only singular point of X on Z is the cusp point, locally w^m = x^2 + y^3:
        # A_2, D_4, E_6, E_8 for m = 2..5 (Milnor 2(m-1) checked by the oracle), and for
        # ADE points the number k of exceptional curves equals the Milnor number.
        k_cusp = 2*(m - 1)
        slope = None
        if g >= 2 and all(g - r['drop_per_value'] >= 1 for r in rows):
            slope = 4*g + 6 - S_count - n - k_cusp      # admissible c_inf <= slope
            ok &= slope >= 1
        ok &= D5 and suzuki and deligne and hodge
        out['dirs'][name] = {'zeta': zeta, 'n': n, 'g': g, 'rows': rows, 'sumG': sumG,
                             'D5': D5, 'suzuki': suzuki, 'deligne': deligne,
                             'hodge_adj': hodge, 'c_inf_max_for_slope': slope,
                             'total_drop': sumG // 2}
    out['ok'] = bool(ok)
    return out

if __name__ == '__main__':
    res = [run(m) for m in (2, 3, 4, 5)]
    json.dump(res, open(sys.argv[1] if len(sys.argv) > 1 else 'control_predict.json', 'w'),
              indent=1, default=str)
    for r in res:
        print('m=%d mu=%d ok=%s' % (r['m'], r['mu'], r['ok']))
        for k, d in r['dirs'].items():
            if isinstance(d, str):
                print('  ', k, d); continue
            print('   %-8s zeta=%d n=%d g=%d totaldrop=%d D5=%s Suz=%s Del=%s Hodge=%s slope_cmax=%s'
                  % (k, d['zeta'], d['n'], d['g'], d['total_drop'], d['D5'], d['suzuki'],
                     d['deligne'], d['hodge_adj'], d['c_inf_max_for_slope']))
            print('            rows', [(x['num_values'], x['e'], x['G']) for x in d['rows']])
    print('ALL OK' if all(r['ok'] for r in res) else 'FAIL')
