import sys
sys.path.insert(0, '/tmp/claude-1000/-home-ert-proj-jc2/1921d3ff-205c-4b94-934e-be184602f9d8/scratchpad/opus-T5')
import sympy as S
from builder import Builder
from common import r, w, A0, A1, A2, W, Y, U, ex
import higher as H
from gen_common_hi import RHI, RHI_DER, base_definitions, deriv_definitions, \
    tail_definitions, tail_expr, tail_bridge

OUT = '/tmp/claude-1000/-home-ert-proj-jc2/1921d3ff-205c-4b94-934e-be184602f9d8/scratchpad/opus-T5/identities_2_7.json'

B = Builder(
    '(m,n)=(2,7)',
    'Chart-system emptiness certificate at (m,n)=(2,7), degrees (p,q)=(32,112)',
    {'note': 'research/general-pq-carry-20260911/chart-system-two-five-seven-certificates.md',
     'reproducer': 'research/general-pq-carry-20260911/solve_chart_system_two_five_seven.py',
     'reproducer_sha256': 'd22f3c83b835a76669023d38a23f815d9625e2aa47fdca450a3a066b18627080',
     'reproducer_modes_replayed': '--all (exit 0, 100.6 s, 145 PASS lines; the (2,7) block is everything '
                                  'after "VERIFIED 87 exact identities")',
     'high_row_parametrization': 'research/general-pq-carry-20260911/chart-system-two-three-certificate.md',
     'polygon_note': 'research/general-pq-carry-20260911/chart-polygon-consequences.md',
     'repository_commit': 'd7aef41 (branch chris)'},
    'The finite literal cubic-chart system at d=4 with m=2, n=7, c=lambda_0=1, '
    'J_(r,w)(F,G) = -kappa*w.  This is the first d=4 case beyond the published degree bounds '
    '(Moh 100, Nguyen 104).  Emptiness for kappa != 0 at that fixed system only.')
B.conventions({
    'chart': 'r = x*y^3 - c*y, w = 1/y; c = lambda_0 = 1.',
    'jacobian': 'J(X,Y) = D(X)*dY/dw - dX/dw*D(Y).',
    'derivation': 'A0,A1,A2,W,Y,U are ring variables; dA0,...,dU are their independent formal '
                  'r-derivatives.  K = r*Y - A2*W is a definition.',
    'shifted_chart': 'From the "coordinate change" group on, the chart is the polynomially shifted '
                     'one w_old = w + r, in which A2 = a*r - 1, A1 = b*r^2 + d*r + a, '
                     'A0 = e*r^3 + f*r^2 + g*r + h.  The right-hand side becomes -kappa*(w+r) and '
                     'row w^0 enters the certificate for the first time.',
    'row_zero': 'Row w^0 reads N_5 = kappa*r/10 + kappa*a/4 in the shifted chart.',
    'normalization': 'An identity holds iff together/cancel/expand of (lhs - rhs) is the zero polynomial.',
    'engine': 'Identities marked engine="sparse" are coefficient extractions after substituting the '
              'parametrization into a stored expanded polynomial; they are evaluated in a sparse '
              'polynomial ring for speed.  The arithmetic is the same expansion.',
})
B.ring('RHI', RHI, RHI_DER, 'Generic-coefficient ring of the (2,n) high-row solution.')
base_definitions(B, with_q45=True)
for n in (1, 3, 5, 7):
    B.define('P%d' % n, ex(H.P[n]), 'RHI',
             note='polynomial part in w of F^(%d/2).' % n)
deriv_definitions(B, ['A', 'Bq', 'Cq', 'Sigma', 'Q3', 'S3', 'Q4', 'S4', 'Q5', 'F',
                      'P1', 'P3', 'P5', 'P7'])
D3 = ex(H.jac(H.F, H.P[3])); D5 = ex(H.jac(H.F, H.P[5])); D7 = ex(H.jac(H.F, H.P[7]))
for nm, dv in (('D3', D3), ('D5', D5), ('D7', D7)):
    assert S.degree(dv, w) <= 4
    for i in range(5):
        B.define('%s_row%d' % (nm, i), ex(S.Poly(dv, w).nth(i)), 'RHI',
                 note='coefficient of w^%d in %s = J(F,P%s).' % (i, nm, nm[1]))

B.ident('I27.01', 'descent_gives_polynomial_Y', 'load-bearing', 'poly', 'RHI',
        'Kd + A2*W', 'r*Y', 'Descent: K + A2*W = r*Y with Y polynomial.')
B.ident('I27.02', 'R2_equals_r_times_Ep', 'load-bearing', 'poly', 'RHI',
        '(Kd + A2*W)**2 + r*W*(2*U + A1*W)', 'r*Ep', 'R2 = r*E, no coefficient inversion.')
B.ident('I27.03', 'square_root_parametrization', 'load-bearing', 'poly', 'RHI',
        'A**2 + Bq', 'F', 'F = A^2 + Bq.')
B.ident('I27.04', 'quotient_Cq', 'load-bearing', 'poly', 'RHI',
        'Bq**2 - A*Cq', 'Sigma', 'Cq = [Bq^2/A]_+.')
B.ident('I27.05', 'quotient_Cq_remainder_degree', 'load-bearing', 'support', 'RHI',
        'Sigma', None, 'deg_w Sigma <= 2 < 3 = deg_w A.', weights={'w': 1}, bound=2)
B.ident('I27.06', 'quotient_Q3', 'load-bearing', 'poly', 'RHI',
        'Bq**3 - A*Q3', 'S3', 'Q3 = [Bq^3/A]_+.')
B.ident('I27.07', 'quotient_Q3_remainder_degree', 'load-bearing', 'support', 'RHI',
        'S3', None, 'deg_w S3 <= 2 < 3.', weights={'w': 1}, bound=2)
B.ident('I27.08', 'quotient_Q4', 'load-bearing', 'poly', 'RHI',
        'Bq**4 - A*Q4', 'S4', 'Q4 = [Bq^4/A]_+.')
B.ident('I27.09', 'quotient_Q4_remainder_degree', 'load-bearing', 'support', 'RHI',
        'S4', None, 'deg_w S4 <= 2 < 3.', weights={'w': 1}, bound=2)
B.ident('I27.10', 'quotient_Q5', 'load-bearing', 'poly', 'RHI',
        'Bq**5 - A**3*Q5', 'S5', 'Q5 = [Bq^5/A^3]_+.')
B.ident('I27.11', 'quotient_Q5_remainder_degree', 'load-bearing', 'support', 'RHI',
        'S5', None, 'deg_w S5 <= 8 < 9 = deg_w A^3.', weights={'w': 1}, bound=8)
for n, ell in ((3, 1), (5, 2), (7, 3)):
    pre = sum(S.binomial(S.Rational(n, 2), k) * S.Symbol('X')**(n - 2 * k) * S.Symbol('Zc')**k
              for k in range(ell + 1))
    B.ring('RPR%d' % n, ['X', 'Zc'], {}, 'Binomial-prefix ring at n=%d.' % n)
    B.define('pre%d' % n, ex(pre), 'RPR%d' % n)
    B.ident('I27.%02d' % (12 + (n - 3) // 2), 'product_rule_prefix_n%d' % n, 'load-bearing', 'poly',
            'RPR%d' % n,
            '2*X*(%s) - (%s) + (%s)*Zc**%d'
            % (S.sstr(S.diff(pre, S.Symbol('Zc'))), S.sstr(S.diff(pre, S.Symbol('X'))),
               S.sstr(S.binomial(S.Rational(n, 2), ell)), ell),
            '0', 'Product rule for the binomial prefix at n=%d.' % n)
B.ident('I27.15', 'D3_formula', 'load-bearing', 'poly', 'RHI',
        'Dr_F*Dw_P3 - Dw_F*Dr_P3',
        '(3/8)*((Dr_Bq*Dw_Cq - Dw_Bq*Dr_Cq) - 2*(Dr_A*Dw_Sigma - Dw_A*Dr_Sigma))',
        'J(F,P3) = (3/8)*(J(Bq,Cq) - 2*J(A,Sigma)).')
B.ident('I27.16', 'D5_formula', 'load-bearing', 'poly', 'RHI',
        'Dr_F*Dw_P5 - Dw_F*Dr_P5',
        '(5/16)*((Dr_Bq*Dw_Q3 - Dw_Bq*Dr_Q3) - 2*(Dr_A*Dw_S3 - Dw_A*Dr_S3))',
        'J(F,P5) = (5/16)*(J(Bq,Q3) - 2*J(A,S3)).')
B.ident('I27.17', 'D7_formula', 'load-bearing', 'poly', 'RHI',
        'Dr_F*Dw_P7 - Dw_F*Dr_P7',
        '(35/128)*((Dr_Bq*Dw_Q4 - Dw_Bq*Dr_Q4) - 2*(Dr_A*Dw_S4 - Dw_A*Dr_S4))'
        ' - (7/256)*(Dr_F*Dw_Q5 - Dw_F*Dr_Q5)',
        'J(F,P7) = (35/128)*(J(Bq,Q4) - 2*J(A,S4)) - (7/256)*J(F,Q5).')
for n in (3, 5, 7):
    B.ident('I27.%02d' % (17 + (n - 1) // 2), 'D%d_rows' % n, 'load-bearing', 'poly', 'RHI',
            'Dr_F*Dw_P%d - Dw_F*Dr_P%d' % (n, n),
            'D%d_row4*w**4 + D%d_row3*w**3 + D%d_row2*w**2 + D%d_row1*w + D%d_row0' % ((n,) * 5),
            'deg_w J(F,P%d) <= 4: chart rows above w^4 vanish identically.' % n)
B.ident('I27.21', 'residual_system_shape', 'load-bearing', 'poly', 'RHI',
        'Dr_F*(Dw_P7 + lambda5*Dw_P5 + lambda3*Dw_P3 + lambda1*Dw_P1)'
        ' - Dw_F*(Dr_P7 + lambda5*Dr_P5 + lambda3*Dr_P3 + lambda1*Dr_P1)',
        '(Dr_F*Dw_P7 - Dw_F*Dr_P7) + lambda5*(Dr_F*Dw_P5 - Dw_F*Dr_P5)'
        ' + lambda3*(Dr_F*Dw_P3 - Dw_F*Dr_P3) - lambda1*(Dr_A*Dw_Bq - Dw_A*Dr_Bq)',
        'J(F,G) = D7 + lambda5*D5 + lambda3*D3 - lambda1*J(A,Bq); the residual (2,7) system is this '
        'plus kappa*w = 0.')
B.define('P7shift', ex(H.P[7].subs(U, U + S.Symbol('delta')) - H.P[7]), 'RHI',
         note='P7(U -> U+delta) - P7.')
B.ident('I27.22', 'target_translation_n7', 'load-bearing', 'poly', 'RHI',
        'P7shift', '(7/2)*delta*P5 + (35/8)*delta**2*P3 + (35/16)*delta**3*A',
        'The constant target translation F -> F + delta removes lambda5 and rewrites the lower '
        'constants; no zero stratum is lost.')
print('stage1', len(B.data['identities']))

# ================================================================ stage 2: tails
info = {n: tail_definitions(B, n) for n in (1, 3, 7)}
idx = 23
for n in (1, 3, 7):
    lhs, rhsname = tail_bridge(B, n, info[n])
    B.ident('I27.%02d' % idx, 'tail_bridge_n%d' % n, 'load-bearing', 'rat', 'RHI',
            lhs, rhsname,
            'r^4*w^6*(J(F,P%d) + J(F,L%d)) has w-degree <= 5, i.e. every nonnegative w-row of '
            'J(F,P%d) + J(F,L%d) cancels.' % (n, n, n, n))
    idx += 1
    B.ident('I27.%02d' % idx, 'tail_bridge_degree_n%d' % n, 'load-bearing', 'support', 'RHI',
            rhsname, None, 'deg_w of the stored tail remainder at n=%d is <= 5.' % n,
            weights={'w': 1}, bound=5)
    idx += 1

R2E = ['r', 'w', 'a0', 'a1', 'a2', 'b0', 'b1', 'b2'] + ['c%d' % i for i in range(1, 6)] \
    + ['da0', 'da1', 'da2', 'db0', 'db1', 'db2'] + ['dc%d' % i for i in range(1, 6)] \
    + ['Cint', 'kappa', 'N5f', 'dN5f', 'aa']
B.ring('R2E', R2E,
       dict([('r', '1'), ('w', '0'), ('Cint', '0'), ('kappa', '0'), ('aa', '0'), ('N5f', 'dN5f')]
            + [(x, 'd' + x) for x in ('a0', 'a1', 'a2', 'b0', 'b1', 'b2')]
            + [('c%d' % i, 'dc%d' % i) for i in range(1, 6)]),
       'Generic ring for the five rational Euler row reductions, including row w^0.  '
       'F = Af^2 + b2*w^2 + b1*w + b0 with Af = -r*w^3 + a2*w^2 + a1*w + a0, and the Laurent tail '
       'L = sum_(i=1..5) c_i*w^(-i).  N5f is the fifth numerator, aa the shifted parameter a.')
a0s, a1s, a2s, b0s, b1s, b2s = S.symbols('a0 a1 a2 b0 b1 b2')
da0s, da1s, da2s, db0s, db1s, db2s = S.symbols('da0 da1 da2 db0 db1 db2')
cc_ = S.symbols('c1:6'); dcc_ = S.symbols('dc1:6')
Cint, kap_, N5f, dN5f, aas = S.symbols('Cint kappa N5f dN5f aa')
Af = -r * w**3 + a2s * w**2 + a1s * w + a0s
Ff = Af**2 + b2s * w**2 + b1s * w + b0s
Lf = sum(cc_[i - 1] / w**i for i in range(1, 6))
PAIRS = ((a0s, da0s), (a1s, da1s), (a2s, da2s), (b0s, db0s), (b1s, db1s), (b2s, db2s),
         (N5f, dN5f)) + tuple(zip(cc_, dcc_))
DE = lambda x: S.diff(x, r) + sum(S.diff(x, vv) * dv for vv, dv in PAIRS)
Jf = -(DE(Ff) * S.diff(Lf, w) - S.diff(Ff, w) * DE(Lf))
Jhat = S.expand(S.cancel(S.together(S.expand(w**6 * Jf))))
assert not S.fraction(S.together(Jhat))[1].free_symbols
B.define('Ff', ex(Ff), 'R2E')
B.define('Dr_Ff', ex(DE(Ff)), 'R2E', kind='derivative', of='Ff', wrt='r')
B.define('Dw_Ff', ex(S.diff(Ff, w)), 'R2E', kind='derivative', of='Ff', wrt='w')
B.define('Jhat', ex(Jhat), 'R2E', note='w^6*(-J(Ff,L)) for the generic tail L; w-degree 10.')
dLstr = ' + '.join('dc%d/w**%d' % (i, i) for i in range(1, 6))
dwLstr = ' + '.join('(-%d)*c%d/w**%d' % (i, i, i + 1) for i in range(1, 6))
B.ident('I27.%02d' % idx, 'Jhat_definition', 'load-bearing', 'rat', 'R2E',
        '-w**6*(Dr_Ff*(%s) - Dw_Ff*(%s))' % (dwLstr, dLstr), 'Jhat',
        'The stored polynomial Jhat is w^6*(-J(Ff,L)).')
idx += 1
for nm, label, sub, pw, rhs, claim in [
    ('row4_rational_euler', 'row 4', {}, 10, '2*r*(3*r*dc1 + c1)',
     'Chart row w^4: 2*r*(3*r*t1\' + t1); homogeneous solutions are multiples of r^(-1/3), so a '
     'rational t1 vanishes.'),
    ('row3_rational_euler', 'row 3', {'c1': '0', 'dc1': '0'}, 9, '2*r*(3*r*dc2 + 2*c2)',
     'Chart row w^3 after t1 = 0: 2*r*(3*r*t2\' + 2*t2); homogeneous solutions r^(-2/3).'),
    ('row2_first_integral', 'row 2', {'c1': '0', 'dc1': '0', 'c2': '0', 'dc2': '0'}, 8,
     '6*r*(c3 + r*dc3)',
     'Chart row w^2 after t1 = t2 = 0: 6*r*d(r*t3)/dr, so r*t3 = C is retained as an integration constant.'),
]:
    B.ident('I27.%02d' % idx, nm, 'load-bearing', 'coeff', 'R2E', 'Jhat', rhs, claim,
            subs=sub or None, subs_ring='R2E', coeff_var='w', coeff_power=pw)
    idx += 1
B.ident('I27.%02d' % idx, 'row1_inhomogeneous_euler', 'load-bearing', 'coeff', 'R2E',
        'r**2*Jhat', '6*r**4*dc4 + 8*r**3*c4 + 4*Cint*r*a2 - 6*Cint*r**2*da2',
        'Chart row w^1 after t1 = t2 = 0 and r*t3 = C.',
        subs={'c1': '0', 'dc1': '0', 'c2': '0', 'dc2': '0', 'c3': 'Cint/r', 'dc3': '-Cint/r**2'},
        subs_ring='R2E', coeff_var='w', coeff_power=7)
idx += 1
B.ident('I27.%02d' % idx, 'row1_unique_rational_solution', 'load-bearing', 'rat', 'R2E',
        '6*r**2*(Cint*da2/r**2 - 2*Cint*a2/r**3 + kappa/(2*r**2))'
        ' + 8*r*(Cint*a2/r**2 - kappa/(2*r)) + 4*Cint*a2/r - 6*Cint*da2', '-kappa',
        'Row 1 equals -kappa exactly for t4 = C*a2/r^2 - kappa/(2*r).')
idx += 1
# ---- row zero, used for the first time at n = 7
t3v = Cint / r
t4v = Cint * a2s / r**2 - kap_ / (2 * r)
t5v = (a2s * t4v + a1s * t3v - N5f) / r
Lz = t3v / w**3 + t4v / w**4 + t5v / w**5
Jz = -(DE(Ff) * S.diff(Lz, w) - S.diff(Ff, w) * DE(Lz))
Jzp = S.expand(S.cancel(S.together(S.expand(r**4 * w**6 * Jz))))
assert not S.fraction(S.together(Jzp))[1].free_symbols
B.define('Jzero', ex(Jzp), 'R2E',
         note='r^4*w^6*(-J(Ff,L)) after t1 = t2 = 0, t3 = C/r, t4 = C*a2/r^2 - kappa/(2r) and '
              't5 = (a2*t4 + a1*t3 - N5)/r.')
dt3 = '-Cint/r**2'
dt4 = 'Cint*da2/r**2 - 2*Cint*a2/r**3 + kappa/(2*r**2)'
t5s = '((a2*(%s) + a1*(%s) - N5f)/r)' % (S.sstr(t4v), S.sstr(t3v))
dt5 = S.sstr(DE(t5v))
Lzs = '(%s)/w**3 + (%s)/w**4 + %s/w**5' % (S.sstr(t3v), S.sstr(t4v), t5s)
dwLz = S.sstr(S.diff(Lz, w))
B.ident('I27.%02d' % idx, 'Jzero_definition', 'load-bearing', 'rat', 'R2E',
        '-r**4*w**6*(Dr_Ff*(%s) - Dw_Ff*(%s))' % (dwLz, dt5 and '(%s)/w**3 + (%s)/w**4 + (%s)/w**5'
                                                  % (dt3, dt4, dt5)), 'Jzero',
        'The stored polynomial Jzero is r^4*w^6*(-J(Ff,L)) with the four already determined tail '
        'coefficients substituted.')
idx += 1
B.ident('I27.%02d' % idx, 'row0_rational_euler', 'load-bearing', 'coeff', 'R2E',
        'Jzero', 'r**4*(kappa*da2 - 6*r*dN5f - 4*N5f)',
        'Row w^0: [w^0](-J(F,L)) = kappa*a2\' - 6*r*N5\' - 4*N5.  This row is used for the first '
        'time at n = 7.',
        coeff_var='w', coeff_power=6)
idx += 1
B.ident('I27.%02d' % idx, 'row0_unique_rational_solution', 'load-bearing', 'poly', 'R2E',
        '6*r*(kappa/10) + 4*(kappa*r/10 + kappa*aa/4) - kappa*(aa + r)', '0',
        'In the shifted chart w_old = w + r the right-hand side of row 0 is -kappa*(w+r), so '
        'N_5 = kappa*r/10 + kappa*a/4; the homogeneous Euler exponent is -2/3, so no extra rational '
        'integration constant is discarded.')
idx += 1
print('stage2', len(B.data['identities']))

# ============================== stage 3: the polynomial shift w_old = w + r
R27c = ['r', 'w', 'a', 'b', 'd', 'e', 'f', 'g', 'h']
B.ring('R27c', R27c, {'r': '1'},
       'The seven A parameters under the polynomial chart shift w_old = w + r.')
pa, pb, pd, pe, pf, pg, ph = S.symbols('a b d e f g h')
Aold = (-r * w**3 + (3 * r * r + pa * r - 1) * w * w
        + (-3 * r**3 + pb * r * r + pd * r + pa) * w + r**4 + pe * r**3 + pf * r * r + pg * r + ph)
Anew = (-r * w**3 + (pa * r - 1) * w * w + ((pb + 2 * pa) * r * r + (pd - 2) * r + pa) * w
        + (pe + pb + pa) * r**3 + (pf + pd - 1) * r * r + (pg + pa) * r + ph)
assert ex(Aold.subs(w, w + r) - Anew) == 0
B.define('Aold', ex(Aold), 'R27c', note='A in the original chart, with A2 = 3r^2 + a*r - 1.')
B.define('Anew', ex(Anew), 'R27c', note='A in the shifted chart, with A2 = a*r - 1.')
B.ident('I27.%02d' % idx, 'A_parameters_under_the_shift', 'load-bearing', 'poly', 'R27c',
        S.sstr(ex(Aold.subs(w, w + r))), 'Anew',
        'The parameter map (a,b,d,e,f,g,h) -> (a, b+2a, d-2, e+b+a, f+d-1, g+a, h) is a bijection '
        'preserving the degree budgets, so the shifted chart covers the full 26-parameter space.')
idx += 1
B.ident('I27.%02d' % idx, 'Y_polynomiality_under_the_shift', 'load-bearing', 'poly', 'RHI',
        '((r*Y - A2*W) + 2*r**2*W) + (A2 - 3*r**2)*W', 'r*(Y - r*W)',
        'Under the shift, K_new + A2_new*W = r*(Y - r*W), so Y_new = Y - r*W stays polynomial and '
        'all B parameters are retained.')
idx += 1
B.ident('I27.%02d' % idx, 'B_coefficients_under_the_shift', 'load-bearing', 'poly', 'RHI',
        S.sstr(ex(H.Bq.subs(w, w + r))),
        'r*W*w**2 + ((r*Y - A2*W) + 2*r**2*W)*w + U + r*(r*Y - A2*W) + r**3*W',
        'B under the shift: W_new = W, K_new = K + 2*r^2*W, U_new = U + r*K + r^3*W.')
idx += 1

# ========================= stage 4: the W = 0 stratum, excluded not saturated
N7 = H.numerators(7)
for i, val in enumerate(N7, 1):
    B.define('N%d_7' % i, ex(val), 'RHI', note='numerator equation N_%d of the (2,7) system.' % i)
csx = lambda i: ('((%s) + lambda3*(%s) + lambda1*(%s))'
                 % (tail_expr(info[7], i), tail_expr(info[3], i), tail_expr(info[1], i)))
for i in range(1, 6):
    terms = ['-r*%s' % csx(i)]
    for coef, j in (('A2', i - 1), ('A1', i - 2), ('A0', i - 3)):
        if j >= 1:
            terms.append('%s*%s' % (coef, csx(j)))
    B.ident('I27.%02d' % idx, 'numerator_N%d_definition' % i, 'load-bearing', 'rat', 'RHI',
            ' + '.join(terms), 'N%d_7' % i,
            'N_%d = -r*c_%d + A2*c_%d + A1*c_%d + A0*c_%d with '
            'c_i = t_i(F^(7/2)) + lambda3*t_i(F^(3/2)) + lambda1*t_i(F^(1/2)).'
            % (i, i, i - 1, i - 2, i - 3))
    idx += 1
B.ident('I27.%02d' % idx, 'W_zero_excluded', 'load-bearing', 'poly', 'RHI',
        'N4_7', '-(7/256)*r**3*Y**5',
        'At W = 0 the fourth numerator equation is N_4 = -(7/256)*r^3*Y^5, which cannot equal the '
        'nonzero constant kappa/2.  The W = 0 stratum is excluded by this identity, not saturated away.',
        subs={'W': '0', 'dW': '0'}, subs_ring='RHI')
idx += 1

# ============================== stage 5: the two polynomial leading-face lemmas
FACE = [('W3_nonzero_e_zero', {'A0': 4, 'A1': 4, 'A2': 2, 'W': 6, 'Y': 6, 'U': 10, 'r': 2, 'w': 1},
         10, 35, 'weights (4,4,2,6,6,10,2,1) on (A0,A1,A2,W,Y,U,r,w): F has weighted degree <= 10 '
                 'and G <= 35, so on r = s^2, w = s*v the leading polynomials are s^10*H(v) and s^35*K(v).'),
        ('W1_nonzero_e_b_f_zero', {'A0': 1, 'A1': 1, 'A2': 1, 'W': 1, 'Y': 1, 'U': 2, 'r': 1, 'w': 0},
         2, 7, 'weights (1,1,1,1,1,2,1,0): F has weighted degree <= 2 and G <= 7, i.e. deg_r F = 2 '
               'and deg_r G = 7.')]
for label, wts, fb, gb, claim in FACE:
    for nm, bound in (('F', fb), ('P7', gb), ('P3', gb), ('A', gb)):
        B.ident('I27.%02d' % idx, 'face_support_%s_%s' % (label, nm), 'load-bearing', 'support',
                'RHI', nm, None, '%s  (%s)' % (claim, nm), weights=wts, bound=bound)
        idx += 1
R27f = ['sf', 'v', 'Hf', 'Kf', 'dHf', 'dKf']
B.ring('R27f', R27f, {}, 'Leading-face ring: H(v), K(v) with dHf = H\'(v), dKf = K\'(v).')
for p1, p2, tag in ((10, 35, 'W3'), (2, 7, 'W1')):
    B.ident('I27.%02d' % idx, 'face_jacobian_%s' % tag, 'load-bearing', 'poly', 'R27f',
            '%d*sf**%d*Hf*sf**%d*dKf - sf**%d*dHf*%d*sf**%d*Kf'
            % (p1, p1 - 1, p2, p1, p2, p2 - 1),
            'sf**%d*(%d*Hf*dKf - %d*dHf*Kf)' % (p1 + p2 - 1, p1, p2),
            'J_(sf,v)(sf^%d*H, sf^%d*K) = sf^%d*(%d*H*K\' - %d*H\'*K); the highest weighted Jacobian '
            'vanishes, so %d*H*K\' - %d*H\'*K = 0 and K^2 is a nonzero constant times H^%d.'
            % (p1, p2, p1 + p2 - 1, p1, p2, p1, p2, p2 // (p1 // 2) if p1 % 2 == 0 else p2))
    idx += 1
R27sq = ['v', 'm0', 'm1', 'm2', 'v0', 'v1', 'v2']
B.ring('R27sq', R27sq, {}, 'Square-remainder ring: M = -v^3 + m2*v^2 + m1*v + m0.')
Mv = -S.Symbol('v')**3 + S.Symbol('m2') * S.Symbol('v')**2 + S.Symbol('m1') * S.Symbol('v') + S.Symbol('m0')
B.define('Mcub', ex(Mv), 'R27sq')
diffsq = ex((Mv + S.Symbol('v2') * S.Symbol('v')**2 + S.Symbol('v1') * S.Symbol('v') + S.Symbol('v0'))**2 - Mv**2)
B.define('SqRem', diffsq, 'R27sq',
         note='(M + v2*v^2 + v1*v + v0)^2 - M^2; if H is a square with polynomial part M and a '
              'remainder of degree <= 2, the corrections v2, v1, v0 must all vanish.')
for pw, sub, rhs, tag in ((5, None, '-2*v2', 'first'), (4, {'v2': '0'}, '-2*v1', 'second'),
                          (3, {'v2': '0', 'v1': '0'}, '-2*v0', 'constant')):
    B.ident('I27.%02d' % idx, 'square_remainder_%s_correction' % tag, 'load-bearing', 'coeff',
            'R27sq', 'SqRem', rhs,
            'The v^%d coefficient of the square remainder is %s, so the %s correction vanishes; '
            'a remainder of degree <= 2 below the square of the cubic M forces M to be the exact '
            'polynomial square root.' % (pw, rhs, tag),
            subs=sub, subs_ring='R27sq', coeff_var='v', coeff_power=pw)
    idx += 1
print('stage3-5', len(B.data['identities']))

# ====================== stage 6: the exact coefficient elimination chain
R27p = (['r', 'a', 'b', 'd', 'e', 'f', 'g', 'h']
        + ['z%d' % i for i in range(5)] + ['y%d' % i for i in range(6)]
        + ['u%d' % i for i in range(8)] + ['lambda3', 'lambda1', 'Cint', 'kappa'])
B.ring('R27p', R27p, {'r': '1'},
       'Parameter ring of the shifted (2,7) chart: A2 = a*r-1, A1 = b*r^2+d*r+a, '
       'A0 = e*r^3+f*r^2+g*r+h, W = sum z_i*r^i (i<=4), Y = sum y_i*r^i (i<=5), '
       'U = sum u_i*r^i (i<=7), plus the Magnus constants lambda1, lambda3, the row-2 integration '
       'constant C and kappa.')


def parsubs(vanished):
    v = set(vanished)
    z = lambda n: ('0' if n in v else n)
    def poly(names):
        parts = []
        for i, nm in enumerate(names):
            if nm in v:
                continue
            parts.append(nm if i == 0 else '%s*r**%d' % (nm, i))
        return ' + '.join(parts) if parts else '0'
    return {'A2': '%s*r - 1' % z('a'),
            'A1': poly(['a', 'd', 'b']),
            'A0': poly(['h', 'g', 'f', 'e']),
            'W': poly(['z%d' % i for i in range(5)]),
            'Y': poly(['y%d' % i for i in range(6)]),
            'U': poly(['u%d' % i for i in range(8)])}


LHS = {1: 'N1_7', 2: 'N2_7', 3: 'N3_7 + Cint', 4: 'N4_7 - kappa/2',
       5: 'N5_7 - kappa*r/10 - kappa*a/4'}
RHSDESC = {1: 'N_1 = 0', 2: 'N_2 = 0', 3: 'N_3 = -C', 4: 'N_4 = kappa/2',
           5: 'N_5 = kappa*r/10 + kappa*a/4 (row w^0)'}
CHAIN = []
V = []


def step(i, k, expect, kill, comment):
    CHAIN.append((i, k, list(V), expect, comment))
    if kill:
        V.append(kill)


step(3, 28, '(35/128)*u7**4', 'u7', 'top r-coefficient of N_3: U7 = 0.')
step(4, 28, '(-7/256)*y5**5', 'y5', 'top r-coefficient of N_4: Y5 = 0.')
step(3, 26, '(7/1024)*z4**6', 'z4', 'W4 = 0.')
step(3, 24, '(35/128)*u6**4', 'u6', 'U6 = 0.')
step(4, 23, '(-7/256)*y4**5', 'y4', 'Y4 = 0.')
V5 = list(V)
step(1, 20, '(35/128)*e**2*z3**4', None,
     'On the branch W3 != 0 this forces e = 0; the branch is then closed by the weighted-face '
     'lemma (and independently by the ideal certificates below), so W3 = 0 unconditionally.')
V = V5 + ['z3']
step(3, 20, '(35/128)*u5**4', 'u5', 'after W3 = 0: U5 = 0.')
step(4, 18, '(-7/256)*y3**5', 'y3', 'Y3 = 0.')
V8 = list(V)
step(1, 16, '(35/128)*e**2*z2**4', 'e', 'branch W2 != 0: e = 0.')
step(3, 16, '(35/128)*u4**4', 'u4', 'branch W2 != 0: U4 = 0.')
step(1, 15, '(35/128)*b**3*z2**4', 'b', 'branch W2 != 0: b = 0.')
step(1, 14, '(35/128)*f**2*z2**4', 'f', 'branch W2 != 0: f = 0.')
step(3, 14, '(7/1024)*z2**6', None, 'branch W2 != 0 contradicts itself, hence W2 = 0.')
V = V8 + ['z2']
step(3, 16, '(35/128)*u4**4', 'u4', 'after W2 = 0: U4 = 0.')
step(4, 13, '(-7/256)*y2**5', 'y2', 'Y2 = 0.')
V15 = list(V)
step(1, 12, '(35/128)*e**2*z1**4', 'e', 'branch W1 != 0: e = 0.')
step(3, 12, '(35/128)*u3**4', 'u3', 'branch W1 != 0: U3 = 0.')
step(1, 11, '(35/128)*b**3*z1**4', 'b', 'branch W1 != 0: b = 0.')
step(1, 10, '(35/128)*f**2*z1**4', 'f',
     'branch W1 != 0: f = 0; the branch is then closed by the second leading-face lemma, so W1 = 0.')
V = V15 + ['z1']
step(3, 12, '(35/128)*u3**4', 'u3', 'after W1 = 0: U3 = 0.')
step(4, 8, '(-7/256)*y1**5', 'y1', 'Y1 = 0.')
step(1, 8, '(35/128)*e**2*z0**4', 'e', 'with W = z0 != 0: e = 0.')
step(3, 8, '(35/128)*u2**4', 'u2', 'U2 = 0.')
step(1, 7, '(35/128)*b**3*z0**4', 'b', 'b = 0.')
step(1, 6, '(35/128)*f**2*z0**4', 'f',
     'f = 0.  What is left is A = r*M(w) + N(w), B = r*B1(w) + B0(w) with W = z0 constant and '
     'deg B1 = 2.')
for cnt, (i, k, van, expect, comment) in enumerate(CHAIN, 1):
    B.ident('I27.%02d' % idx, 'chain_step_%02d' % cnt, 'load-bearing', 'coeff', 'RHI',
            LHS[i], expect,
            'Coefficient of r^%d in "%s" after the parametrization, with %s already zero.  %s'
            % (k, RHSDESC[i], (', '.join(van) if van else 'nothing'), comment),
            subs=parsubs(van), subs_ring='R27p', coeff_var='r', coeff_power=k, engine='sparse')
    idx += 1

# --- the independent ideal certificate for the W3 branch
from sparse_eval import sparse_coeff as _sc
VGB = V5 + ['e']
_loc = {nm: S.Symbol(nm) for nm in R27p}
_par = {S.Symbol(kk): S.sympify(vv, locals=_loc) for kk, vv in parsubs(VGB).items()}
_parm = {A2: _par[S.Symbol('A2')], A1: _par[S.Symbol('A1')], A0: _par[S.Symbol('A0')],
         W: _par[S.Symbol('W')], Y: _par[S.Symbol('Y')], U: _par[S.Symbol('U')]}
_gens = [g for g in R27p if g != 'r']
_lhs = {1: N7[0], 3: N7[2] + S.Symbol('Cint'),
        5: N7[4] - S.Symbol('kappa') * r / 10 - S.Symbol('kappa') * S.Symbol('a') / 4}
GBG = {}
for j, (i, k) in enumerate(((1, 19), (3, 20), (5, 21)), 1):
    gval = ex(_sc(_lhs[i], _parm, 'r', k, _gens))
    GBG[j] = gval
    B.define('GB%d' % j, gval, 'R27p',
             note='coefficient of r^%d in "%s" on the branch e = 0 after W4 = Y5 = U7 = U6 = Y4 = 0; '
                  'a polynomial in b, u5, z3 only.' % (k, RHSDESC[i]))
    B.ident('I27.%02d' % idx, 'groebner_generator_%d' % j, 'auxiliary', 'coeff', 'RHI',
            LHS[i], 'GB%d' % j,
            'The three top-row generators of the W3 branch ideal.',
            subs=parsubs(VGB), subs_ring='R27p', coeff_var='r', coeff_power=k, engine='sparse')
    idx += 1
u5s, z3s, bs = S.symbols('u5 z3 b')
COF = {
 'u5**7': (
  '16*(-123133888*b**8*z3 + 30783472*b**7*u5 - 902129392*b**6*z3**2 - 860252200*b**5*u5*z3'
  ' + 257978368*b**4*u5**2 + 547903808*b**4*z3**3 - 243251412*b**3*u5*z3**2'
  ' + 174822360*b**2*u5**2*z3 - 247406934*b**2*z3**4 - 155958080*b*u5**3 + 80240914*b*u5*z3**3'
  ' + 161480430*u5**2*z3**2 + 77542287*z3**5)/2756102475',
  '-64*(30783472*b**7*z3 + 225532348*b**5*z3**2 + 257978368*b**4*u5*z3 - 136975952*b**3*z3**3'
  ' - 59114760*b**2*u5*z3**2 - 155958080*b*u5**2*z3 + 28506669*b*z3**4 - 157491570*u5**3'
  ' + 3988860*u5*z3**3)/2756102475',
  '32*(-153917360*b**8 - 1073790664*b**6*z3 - 1397633992*b**5*u5 + 1089181204*b**4*z3**2'
  ' - 476082766*b**2*z3**3 + 130566765*z3**4)/2756102475'),
 'z3**10': (
  '-1024*(-866656*b**7*z3 + 216664*b**6*u5 + 349160*b**5*z3**2 - 1586116*b**4*u5*z3'
  ' + 279916*b**3*u5**2 - 108808*b**3*z3**3 + 747936*b**2*u5*z3**2 - 16674*b*u5**2*z3'
  ' + 146931*b*z3**4 - 22610*u5**3 + 21964*u5*z3**3)/61047',
  '1024*z3*(866656*b**6 - 349160*b**4*z3 + 1119664*b**3*u5 + 108808*b**2*z3**2'
  ' - 202356*b*u5*z3 - 90440*u5**2 + 8721*z3**3)/61047',
  '-4096*b*(-541660*b**6 + 407806*b**4*z3 - 1078952*b**3*u5 - 110530*b**2*z3**2'
  ' + 673113*b*u5*z3 + 110458*z3**3)/61047')}
for tgt, cof in COF.items():
    B.ident('I27.%02d' % idx, 'ideal_certificate_%s' % tgt.replace('**', 'p'), 'auxiliary',
            'poly', 'R27p',
            '(%s)*GB1 + (%s)*GB2 + (%s)*GB3' % cof, tgt,
            'Explicit linear_combination certificate: %s lies in the ideal generated by the three '
            'top-row generators of the W3 branch.  This replaces the Groebner-basis oracle of the '
            'reproducer and independently confirms the branch closure that the weighted-face lemma '
            'already gives.' % tgt.replace('**', '^'))
    idx += 1
print('stage6', len(B.data['identities']))

# ================================= stage 7: the reduced rational endgame
vv = S.Symbol('v'); ss = S.Symbol('s')
R27q = ['r', 'v', 'Mf', 'Nf', 'B1', 'B0']
B.ring('R27q', R27q, {}, 'Completion of the quadratic in r: F = (r*M+N)^2 + r*B1 + B0 with '
                         'M, N, B1, B0 rational functions of w (written v here).')
Mf, Nf, B1f, B0f = S.symbols('Mf Nf B1 B0')
B.ident('I27.%02d' % idx, 'completion_of_the_quadratic', 'load-bearing', 'rat', 'R27q',
        '(r*Mf + Nf + B1/(2*Mf))**2 + (B0 - Nf*B1/Mf - B1**2/(4*Mf**2))',
        '(r*Mf + Nf)**2 + r*B1 + B0',
        'With s = M*r + T0, T0 = N + B1/(2M) and D = B0 - N*B1/M - B1^2/(4M^2) one has F = s^2 + D.')
idx += 1
R27ch = ['Mf', 's', 'Fs', 'Fv', 'Gs', 'Gv', 'sv']
B.ring('R27ch', R27ch, {}, 'Chain-rule ring for the change (r,v) -> (s,v) with s = M*r + T0: '
                           'dr = M ds and dv|_r = dv|_s + sv*ds, where sv = dT0/dv + r*dM/dv.')
B.ident('I27.%02d' % idx, 'chain_rule_jacobian', 'load-bearing', 'poly', 'R27ch',
        '(Mf*Fs)*(Gv + sv*Gs) - (Fv + sv*Fs)*(Mf*Gs)', 'Mf*(Fs*Gv - Fv*Gs)',
        'J_(r,v)(F,G) = M*(F_s*G_v - F_v*G_s) in the (s,v) coordinates; with F = s^2 + D this is '
        'M*(2*s*G_v - D\'*G_s).  Together with I27 completion_of_the_quadratic this is the exact '
        'content of the reproducer check "direct Jacobian under rational square completion".')
idx += 1
R27rhs = ['s', 'T0', 'Mf', 'v', 'kappa']
B.ring('R27rhs', R27rhs, {}, 'Right-hand side after the square completion.')
B.ident('I27.%02d' % idx, 'right_hand_side_after_completion', 'load-bearing', 'rat', 'R27rhs',
        '-kappa*((s - T0)/Mf + v)/Mf', '-kappa*s/Mf**2 + kappa*(T0/Mf**2 - v/Mf)',
        'J_(r,w)(F,G) = -kappa*(r+w) becomes 2*s*G_v - D\'*G_s = -kappa*s/M^2 + kappa*(T0/M^2 - v/M).')
idx += 1
R27op = ['s', 'Dq', 'dDq', 'H0', 'dH0', 'c2', 'c4', 'c6', 'delta1', 'delta3', 'delta5']
B.ring('R27op', R27op, {}, 'Even/odd recurrence ring.  op(X) = 2*s*X_v - D\'*X_s; Dq = D, '
                           'dDq = D\'(v), H0 = H0(v), dH0 = H0\'(v).')
Dq, dDq, H0, dH0 = S.symbols('Dq dDq H0 dH0')
c2, c4, c6 = S.symbols('c2 c4 c6')
d1, d3, d5 = S.symbols('delta1 delta3 delta5')
F0 = ss**2 + Dq
even = c6 * F0**3 + c4 * F0**2 + c2 * F0 + H0
even_v = S.expand(S.diff(even, Dq) * dDq + S.diff(even, H0) * dH0)
even_s = S.expand(S.diff(even, ss))
assert ex(2 * ss * even_v - dDq * even_s - 2 * ss * dH0) == 0
B.define('even_v', even_v, 'R27op', note='d/dv of the even part c6*F^3 + c4*F^2 + c2*F + H0.')
B.define('even_s', even_s, 'R27op', note='d/ds of the even part.')
B.ident('I27.%02d' % idx, 'even_recurrence', 'load-bearing', 'poly', 'R27op',
        '2*s*even_v - dDq*even_s', '2*s*dH0',
        'op(even part) = 2*s*H0\'.  Matching the s^1 coefficient of the right-hand side gives '
        'H0\' = -kappa/(2*M^2), so 1/M^2 must have a rational primitive.')
idx += 1
odd = (ss**7 + S.Rational(7, 2) * Dq * ss**5 + S.Rational(35, 8) * Dq**2 * ss**3
       + S.Rational(35, 16) * Dq**3 * ss
       + d5 * (ss**5 + S.Rational(5, 2) * Dq * ss**3 + S.Rational(15, 8) * Dq**2 * ss)
       + d3 * (ss**3 + S.Rational(3, 2) * Dq * ss) + d1 * ss)
RD = S.Rational(35, 16) * Dq**3 + S.Rational(15, 8) * d5 * Dq**2 + S.Rational(3, 2) * d3 * Dq + d1
odd_v = S.expand(S.diff(odd, Dq) * dDq)
odd_s = S.expand(S.diff(odd, ss))
assert ex(2 * ss * odd_v - dDq * odd_s + dDq * RD) == 0
B.define('odd_v', odd_v, 'R27op', note='d/dv of the odd part, all Magnus constants retained.')
B.define('odd_s', odd_s, 'R27op', note='d/ds of the odd part.')
B.define('RD', ex(RD), 'R27op', note='R(D) = (35/16)*D^3 + (15/8)*delta5*D^2 + (3/2)*delta3*D + delta1.')
B.ident('I27.%02d' % idx, 'odd_recurrence', 'load-bearing', 'poly', 'R27op',
        '2*s*odd_v - dDq*odd_s', '-dDq*RD',
        'op(odd part) = -D\'*R(D) with every constant delta1, delta3, delta5 retained; the odd part '
        'of the equation is D\'*R(D) = kappa*(v/M - T0/M^2).')
idx += 1

# --- residues of 1/M^2 for the three cubic root patterns
R27res = ['v', 'sep', 'cc1', 'cc2', 'cc3']
B.ring('R27res', R27res, {}, 'Residue ring for 1/M^2 at the roots of a cubic M.')
cc1, cc2, cc3, sep = S.symbols('cc1 cc2 cc3 sep')
localM = cc1 * vv + cc2 * vv**2 + cc3 * vv**3
rest = S.cancel(S.together(vv**2 / localM**2 - 1 / cc1**2 + 2 * cc2 * vv / cc1**3) / vv**2)
assert S.cancel(S.together(vv**2 / localM**2 - (1 / cc1**2 - 2 * cc2 * vv / cc1**3 + vv**2 * rest))) == 0
B.ident('I27.%02d' % idx, 'simple_root_residue', 'load-bearing', 'rat', 'R27res',
        'v**2/(cc1*v + cc2*v**2 + cc3*v**3)**2',
        '1/cc1**2 - 2*cc2*v/cc1**3 + v**2*(%s)' % S.sstr(rest),
        'At a simple root of the cubic M the residue of 1/M^2 is -M\'\'/(M\')^3 = -2*cc2/cc1^3; three '
        'distinct roots would force the nonzero linear polynomial M\'\' to vanish at all three.')
idx += 1
ap = S.apart(1 / (vv**4 * (vv - sep)**2), vv)
assert S.cancel(S.together(1 / (vv**4 * (vv - sep)**2) - ap)) == 0
B.ident('I27.%02d' % idx, 'double_plus_simple_root_residue', 'load-bearing', 'rat', 'R27res',
        '1/(v**4*(v - sep)**2)', S.sstr(ap),
        'For M = -v^2*(v-sep) (a double and a simple root at distance sep != 0) the partial fraction '
        'decomposition of 1/M^2 has the coefficient -4/sep^5 at 1/(v-sep), which is nonzero; so '
        '1/M^2 has no rational primitive in this case either.')
idx += 1
B.ident('I27.%02d' % idx, 'triple_root_rational_primitive', 'load-bearing', 'rat', 'R27res',
        '1/v**6', '1/(-v**3)**2',
        'Only the triple root survives: d/dv(-1/(5*v^5)) = 1/v^6 = 1/(-v^3)^2, so after a constant '
        'w-shift M = -v^3.')
idx += 1

# --- pole-order contradiction for the three vanishing orders of B1
R27pole = ['v', 'bet', 'bextra1', 'bextra2', 'n0', 'n1', 'n2', 'cq0', 'cq1',
           'shift', 'kappa', 'delta1', 'delta3', 'delta5']
B.ring('R27pole', R27pole, {},
       'Terminal pole-order ring.  M = -v^3, B1 = v^order*(bet + ...), N = n0+n1*v+n2*v^2, '
       'B0 = cq0 + cq1*v; D = B0 - N*B1/M - B1^2/(4*M^2).')
bet, bx1, bx2 = S.symbols('bet bextra1 bextra2')
n0, n1, n2, cq0, cq1, shiftv = S.symbols('n0 n1 n2 cq0 cq1 shift')
kapS, D1, D3, D5 = S.symbols('kappa delta1 delta3 delta5')
for order in (0, 1, 2):
    mp = -vv**3
    bp = vv**order * (bet + (bx1 * vv if order <= 1 else 0) + (bx2 * vv * vv if order == 0 else 0))
    np = n0 + n1 * vv + n2 * vv * vv
    cp = cq0 + cq1 * vv
    dp = S.cancel(cp - np * bp / mp - bp * bp / (4 * mp * mp))
    tp = np + bp / (2 * mp)
    pole = 6 - 2 * order
    rpoly = (S.Rational(35, 16) * dp**3 + S.Rational(15, 8) * D5 * dp**2
             + S.Rational(3, 2) * D3 * dp + D1)
    left = S.diff(dp, vv) * rpoly
    right = kapS * ((vv + shiftv) / mp - tp / mp**2)
    lp, rp = 4 * pole + 1, 9 - order
    bps = S.sstr(bp)
    dps = '((%s) - (%s)*(%s)/(%s) - (%s)**2/(4*(%s)**2))' % (S.sstr(cp), S.sstr(np), bps,
                                                            S.sstr(mp), bps, S.sstr(mp))
    for tag, expr, pw, val, why in [
        ('leading_pole_of_D', dp, pole, -bet**2 / 4,
         'the -B1^2/(4*M^2) term dominates, so D has pole order exactly %d at v=0' % pole),
        ('left_leading_coefficient', left, lp, -S.Rational(35, 4096) * pole * bet**8,
         'the left side D\'*R(D) has pole order %d' % lp),
        ('right_leading_coefficient', right, rp, kapS * bet / 2,
         'the right side kappa*(v/M - T0/M^2) has pole order %d' % rp)]:
        rem = S.cancel(S.together(vv**pw * expr - val) / vv)
        assert S.cancel(S.together(vv**pw * expr - val - vv * rem)) == 0, (order, tag)
        den0 = S.expand(S.denom(S.together(rem)).subs(vv, 0))
        assert den0 != 0
        B.ident('I27.%02d' % idx, 'pole_order%d_%s' % (order, tag), 'load-bearing', 'rat',
                'R27pole',
                'v**%d*(%s)' % (pw, S.sstr(expr)),
                '(%s) + v*(%s)' % (S.sstr(val), S.sstr(rem)),
                'B1 vanishing order %d: %s, with leading coefficient %s and a remainder regular at '
                'v = 0.' % (order, why, S.sstr(val)))
        idx += 1
        B.ident('I27.%02d' % idx, 'pole_order%d_%s_regular' % (order, tag), 'load-bearing', 'poly',
                'R27pole', S.sstr(S.denom(S.together(rem))), S.sstr(den0),
                'The remainder of the previous identity is regular at v = 0: its denominator takes '
                'the nonzero value %s there.' % S.sstr(den0),
                subs={'v': '0'}, subs_ring='R27pole')
        idx += 1
    B.side('S27.pole%d' % order, 'pole_orders_differ_at_B1_order_%d' % order,
           'Left pole order %d != right pole order %d, and both leading coefficients are nonzero '
           '(bet != 0 because B1 has degree two with leading coefficient z != 0, and kappa != 0).'
           % (lp, rp),
           'A comparison of two integers attached to the identities above; the identities supply the '
           'exact leading coefficients, the inequality of the orders is arithmetic.',
           [B.bid('pole_order%d_left_leading_coefficient' % order),
            B.bid('pole_order%d_right_leading_coefficient' % order)])
print('stage7', len(B.data['identities']))

B.renumber('I27.')

# ================================================================ side conditions
B.side('S27.1', 'high_row_exhaustiveness',
       'Every solution of the (2,7) top data, degree budget, descent and chart rows w^5..w^26 is '
       'G = P7 + lambda5*P5 + lambda3*P3 + lambda1*A + (arbitrary polynomial in F).',
       'An induction on the highest nonvanishing row of a difference of two solutions; a quantified '
       'statement about all solutions, not one polynomial identity.  The displayed family is verified '
       'to solve those rows by the D_n row identities.',
       B.bids('D7_rows', 'residual_system_shape'))
B.side('S27.2', 'euler_homogeneous_solutions_are_not_rational',
       'The homogeneous solutions of the row w^4, w^3, w^1 and w^0 Euler equations are multiples of '
       'r^(-1/3), r^(-2/3), r^(-4/3) and r^(-2/3) and are not rational; row w^2 is the one exact '
       'integration and keeps the constant C.',
       'A statement about the solution sets of linear ODEs over C(r).  It converts the row identities '
       'into t1 = t2 = 0, r*t3 = C, t4 = C*a2/r^2 - kappa/(2r) and the single value of N_5.',
       B.bids('row4_rational_euler', 'row3_rational_euler', 'row2_first_integral',
              'row1_inhomogeneous_euler', 'row1_unique_rational_solution',
              'row0_rational_euler', 'row0_unique_rational_solution'))
B.side('S27.3', 'fixed_system_hypotheses',
       'deg W <= 4, deg Y <= 5, deg U <= 7, the seven A parameters, the top data and the leading '
       'forms r^2*(r-w)^6, r^7*(r-w)^21 at (p,q) = (32,112).',
       'Support and degree data of the unknowns, imported from the literal-chart corner theorem '
       '(chart-polygon-consequences.md sections 1-3); not identities.',
       [])
B.side('S27.4', 'kappa_nonzero',
       'kappa != 0, hence N_4 = kappa/2 != 0 and W = z0 != 0 and bet != 0.',
       'An inequation, used as a nonvanishing hypothesis on explicit factors; it is not discharged '
       'by a Rabinowitsch certificate in this case.',
       B.bids('W_zero_excluded'))
B.side('S27.5', 'exhaustive_branch_case_splits',
       'The elimination splits on the highest nonzero coefficient of W (W3, W2, W1, then W = z0) and '
       'at the end on ord_(v=0) B1 in {0,1,2}; both splits are exhaustive and every zero stratum is '
       'kept as its own branch.',
       'A case distinction, not an identity.  Each branch is closed by the stored coefficient '
       'identities or by the two leading-face lemmas.',
       [])
B.side('S27.6', 'leading_face_lemma',
       'From 10*H*K\' - 35*H\'*K = 0 (resp. 2*H*K\' - 7*H\'*K = 0) it follows that K^2 is a nonzero '
       'constant times H^7 and hence that H is a square of a polynomial whose polynomial part is the '
       'cubic M.',
       'A root-multiplicity argument for polynomials in one variable.  The Jacobian face identities '
       'and the square-remainder coefficient identities supply its two algebraic inputs, but the step '
       'from the differential relation to "K^2 = c*H^7" is an integration/multiplicity argument.',
       B.bpre('face_jacobian') + B.bpre('square_remainder'))
B.side('S27.7', 'rational_primitive_of_one_over_M_squared',
       'A cubic M has a rational antiderivative of 1/M^2 only if all three of its roots coincide.',
       'A residue argument: the three stored residue identities exhibit the nonzero residues in the '
       'simple-root and double-plus-simple cases and the primitive in the triple-root case, but the '
       'conclusion quantifies over all root patterns.',
       B.bids('simple_root_residue', 'double_plus_simple_root_residue',
              'triple_root_rational_primitive'))
B.side('S27.8', 'pole_order_inequalities',
       'For B1 vanishing order b in {0,1,2} the two sides of D\'*R(D) = kappa*(v/M - T0/M^2) have '
       'pole orders 25 vs 9, 17 vs 8 and 9 vs 7 at v = 0, which are never equal.',
       'A comparison of integers; the identities supply the exact nonzero leading coefficients at '
       'each order and the regularity of the remainders.',
       B.bpre('pole_order'))
B.side('S27.9', 'localization_discards_no_stratum',
       'Localization in C(r) and later in C(w) is used only to deduce necessary identities from '
       'polynomial identities; the r = 0 behaviour supplied by descent is kept in K + A2*W = r*Y and '
       'the finite zeros of M are treated by residues and pole orders.',
       'A statement about the logical form of the deduction, not an identity.',
       B.bids('descent_gives_polynomial_Y'))
B.side('S27.10', 'shift_does_not_preserve_the_descent_ring',
       'The shift w_old = w + r is an invertible change for the algebraic proof with the right-hand '
       'side transported explicitly; it is NOT claimed to preserve the descent ring.',
       'A scope statement.  The coefficient bijection itself is verified by the three shift identities.',
       B.bids('A_parameters_under_the_shift', 'Y_polynomiality_under_the_shift',
              'B_coefficients_under_the_shift'))

roles = {}
for it in B.data['identities']:
    roles.setdefault(it['role'], []).append(it['id'])
B.dependency(
    'The finite (2,7) chart system with kappa != 0 is empty.  The terminal identities are the pole '
    'identities of the three vanishing orders of B1: in each case the two sides of the reduced '
    'equation have different pole orders at v = 0 with nonzero leading coefficients.',
    roles.get('load-bearing', []), roles.get('auxiliary', []),
    [
        {'step': 1, 'identities': B.bids('descent_gives_polynomial_Y', 'R2_equals_r_times_Ep',
                                         'square_root_parametrization'),
         'what': 'F = A^2 + Bq with K + A2*W = r*Y polynomial (the only place descent enters).'},
        {'step': 2, 'identities': B.bpre('quotient_'),
         'what': 'The Euclidean quotients Cq, Q3, Q4, Q5 with their remainder degree bounds.'},
        {'step': 3, 'identities': B.bpre('product_rule_prefix') + B.bids(
            'D3_formula', 'D5_formula', 'D7_formula', 'D3_rows', 'D5_rows', 'D7_rows',
            'residual_system_shape'),
         'what': 'J(F,P7) = D7 of w-degree <= 4, so chart rows w^5..w^26 vanish identically; only '
                 'rows w^4..w^0 remain.'},
        {'step': 4, 'identities': B.bids('target_translation_n7'),
         'what': 'The constant target translation removes lambda5 with no zero stratum lost.'},
        {'step': 5, 'identities': B.bpre('tail_bridge') + B.bids('Jhat_definition'),
         'what': 'J(F,G) = -J(F,L) on every nonnegative w-row.'},
        {'step': 6, 'identities': B.bids('row4_rational_euler', 'row3_rational_euler',
                                         'row2_first_integral', 'row1_inhomogeneous_euler',
                                         'row1_unique_rational_solution', 'Jzero_definition',
                                         'row0_rational_euler', 'row0_unique_rational_solution')
                                 + B.bpre('numerator_N'),
         'what': 'Rows w^4..w^0 become N_1 = N_2 = 0, N_3 = -C, N_4 = kappa/2 and, in the shifted '
                 'chart, N_5 = kappa*r/10 + kappa*a/4.  Row w^0 is used here for the first time.'},
        {'step': 7, 'identities': B.bids('A_parameters_under_the_shift',
                                         'Y_polynomiality_under_the_shift',
                                         'B_coefficients_under_the_shift', 'W_zero_excluded'),
         'what': 'The shift w_old = w + r is a bijection on the parameter space; W = 0 is excluded '
                 'by the exact N_4 equation.'},
        {'step': 8, 'identities': B.bpre('chain_step_'),
         'what': 'Twenty-five exact coefficient equations reduce the system to A = r*M(w) + N(w), '
                 'B = r*B1(w) + B0(w) with W = z0 != 0 constant and deg B1 = 2.  Each identity is one '
                 'r-coefficient of one numerator equation after the parametrization.'},
        {'step': 9, 'identities': B.bpre('face_support') + B.bpre('face_jacobian')
                                  + B.bpre('square_remainder'),
         'what': 'The two weighted leading-face lemmas close the W3 != 0 and W1 != 0 branches; both '
                 'use the full Jacobian including row w^0.'},
        {'step': 10, 'identities': B.bids('completion_of_the_quadratic', 'chain_rule_jacobian',
                                          'right_hand_side_after_completion', 'even_recurrence',
                                          'odd_recurrence'),
         'what': 'Rational square completion F = s^2 + D; the even part forces H0\' = -kappa/(2*M^2) '
                 'and the odd part gives D\'*R(D) = kappa*(v/M - T0/M^2) with every Magnus constant kept.'},
        {'step': 11, 'identities': B.bids('simple_root_residue', 'double_plus_simple_root_residue',
                                          'triple_root_rational_primitive'),
         'what': '1/M^2 has a rational primitive only for a triple root, so M = -v^3 after a constant shift.'},
        {'step': 12, 'identities': B.bpre('pole_order'),
         'what': 'For every vanishing order of B1 the two sides have different pole orders with '
                 'nonzero leading coefficients: the terminal contradiction.'},
    ])
B.lean([
    '/-',
    'Lean-syntax sketch for the (2,7) chart-system certificate (T5 extraction).',
    'Every identity is a polynomial or rational-function identity over Q in the variables of its',
    'ring.  `ring` closes the `poly` ones, `field_simp; ring` the `rat` ones; the `coeff` ones are',
    'one coefficient of an explicit polynomial after an explicit polynomial substitution, and the',
    '`support` ones are decidable degree bounds on a stored polynomial.',
    '-/',
    '',
    '-- variable (r w A0 A1 A2 W Y U dA0 dA1 dA2 dW dY dU lambda1 lambda3 lambda5 kappa delta : Q)',
    '-- noncomputable def Kd : Q := r*Y - A2*W',
    '-- noncomputable def A  : Q := <definitions["A"].expanded>   -- and so on for each definition',
    '--',
    '-- The 25 elimination steps have the shape',
    '--   example : coeff r 28 (N3_7 + Cint)[A2 := a*r-1, A1 := ..., W := ..., ...] = 35/128*u7^4',
    '--     := by simp only [defs]; ring',
    '-- with the substitution given verbatim in the `subs` field.',
    '--',
    '-- The terminal statements are the pole identities, e.g. for ord B1 = 0:',
    '--   example : v^25*(D\' * R D) = -35/4096*6*bet^8 + v*(remainder) := by field_simp; ring',
    '-- together with the regularity identity for the remainder denominator at v = 0.',
    '--',
    '-- Per-identity sketches are in the `lean` field of each entry of `identities`.',
])
print(B.dump(OUT))
