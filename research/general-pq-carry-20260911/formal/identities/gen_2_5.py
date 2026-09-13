import sys
sys.path.insert(0, '/tmp/claude-1000/-home-ert-proj-jc2/1921d3ff-205c-4b94-934e-be184602f9d8/scratchpad/opus-T5')
import sympy as S
from builder import Builder
from common import r, w, A0, A1, A2, W, Y, U, ex
import higher as H
from gen_common_hi import RHI, RHI_DER, base_definitions, deriv_definitions, \
    tail_definitions, tail_expr, tail_bridge

OUT = '/tmp/claude-1000/-home-ert-proj-jc2/1921d3ff-205c-4b94-934e-be184602f9d8/scratchpad/opus-T5/identities_2_5.json'
l1, l3, kap = S.symbols('lambda1 lambda3 kappa')

B = Builder(
    '(m,n)=(2,5)',
    'Chart-system emptiness certificate at (m,n)=(2,5), degrees (p,q)=(32,80)',
    {'note': 'research/general-pq-carry-20260911/chart-system-two-five-seven-certificates.md',
     'reproducer': 'research/general-pq-carry-20260911/solve_chart_system_two_five_seven.py',
     'reproducer_sha256': 'd22f3c83b835a76669023d38a23f815d9625e2aa47fdca450a3a066b18627080',
     'reproducer_modes_replayed': '--all (exit 0, 100.6 s, 145 PASS lines; 87 of them in the (2,5) block)',
     'high_row_parametrization': 'research/general-pq-carry-20260911/chart-system-two-three-certificate.md',
     'polygon_note': 'research/general-pq-carry-20260911/chart-polygon-consequences.md',
     'repository_commit': 'd7aef41 (branch chris)'},
    'The finite literal cubic-chart system at d=4 with m=2, n=5, c=lambda_0=1, '
    'J_(r,w)(F,G) = -kappa*w.  Emptiness for kappa != 0 at that fixed system only.')

B.conventions({
    'chart': 'r = x*y^3 - c*y, w = 1/y; c = lambda_0 = 1.',
    'jacobian': 'J(X,Y) = D(X)*dY/dw - dX/dw*D(Y).',
    'derivation': 'A0,A1,A2,W,Y,U are ring variables; dA0,...,dU are their independent formal '
                  'r-derivatives.  K = r*Y - A2*W is a definition, not a variable.',
    'high_row_solution': 'G = P5 + lambda3*P3 + lambda1*A + (arbitrary polynomial in F); the '
                         'polynomial-in-F part has zero Jacobian with F and drops out.',
    'tail': 'L_n = sum_(i>=1) t_i(r)*w^(-i) is the Laurent tail of Phi_n = F^(n/2) + sum lambda_j F^(j/2) '
            'at w = infinity; J(F,Phi_n) = 0, so J(F,G) = -J(F,L_n).  The chart rows w^4..w^0 become '
            'the numerator equations N_1 = N_2 = 0, N_3 = -C, N_4 = kappa/2.',
    'normalization': 'An identity holds iff together/cancel/expand of (lhs - rhs) is the zero polynomial.',
})
B.ring('RHI', RHI, RHI_DER,
       'Generic-coefficient ring of the (2,n) high-row solution.')

base_definitions(B, with_q45=False)
for n in (1, 3, 5):
    B.define('P%d' % n, ex(H.P[n]), 'RHI',
             note='polynomial part in w of F^(%d/2) plus the lower Magnus modes.' % n)
deriv_definitions(B, ['A', 'Bq', 'Cq', 'Sigma', 'Q3', 'S3', 'F', 'P1', 'P3', 'P5'])

D3 = ex(H.jac(H.F, H.P[3]))
D5 = ex(H.jac(H.F, H.P[5]))
for nm, dv in (('D3', D3), ('D5', D5)):
    assert S.degree(dv, w) <= 4
    for i in range(5):
        B.define('%s_row%d' % (nm, i), ex(S.Poly(dv, w).nth(i)), 'RHI',
                 note='coefficient of w^%d in %s = J(F,P%s).' % (i, nm, nm[1]))

# ------------------------------------------------------------------ chain
B.ident('I25.01', 'descent_gives_polynomial_Y', 'load-bearing', 'poly', 'RHI',
        'Kd + A2*W', 'r*Y',
        'Descent: K + A2*W = r*Y with Y polynomial (A2(0) = -1 supplies the divisibility).')
B.ident('I25.02', 'R2_equals_r_times_Ep', 'load-bearing', 'poly', 'RHI',
        '(Kd + A2*W)**2 + r*W*(2*U + A1*W)', 'r*Ep',
        'R2 = r*E with E = r*Y^2 + W*(2U + A1*W); no coefficient inversion is used.')
B.ident('I25.03', 'square_root_parametrization', 'load-bearing', 'poly', 'RHI',
        'A**2 + Bq', 'F', 'F = A^2 + Bq, deg_w A = 3, deg_w Bq <= 2.')
B.ident('I25.04', 'quotient_Cq', 'load-bearing', 'poly', 'RHI',
        'Bq**2 - A*Cq', 'Sigma',
        'Cq = [Bq^2/A]_+ : Bq^2 - A*Cq = Sigma = r*Ep*w^2 + R1*w + R0 of w-degree <= 2.')
B.ident('I25.05', 'sigma_rows', 'load-bearing', 'poly', 'RHI',
        'Sigma', 'r*Ep*w**2 + R1*w + R0', 'Sigma splits into the named rows.')
B.ident('I25.06', 'quotient_Q3', 'load-bearing', 'poly', 'RHI',
        'Bq**3 - A*Q3', 'S3', 'Q3 = [Bq^3/A]_+ with remainder S3.')
B.ident('I25.07', 'quotient_Q3_remainder_degree', 'load-bearing', 'support', 'RHI',
        'S3', None, 'deg_w S3 <= 2 < 3 = deg_w A, so Q3 really is the quotient.',
        weights={'w': 1}, bound=2)
for n, ell in ((3, 1), (5, 2)):
    pre = sum(S.binomial(S.Rational(n, 2), k) * S.Symbol('X')**(n - 2 * k) * S.Symbol('Zc')**k
              for k in range(ell + 1))
    B.ring('RPR%d' % n, ['X', 'Zc'], {}, 'Binomial-prefix ring for the product-rule identity at n=%d.' % n)
    B.define('pre%d' % n, ex(pre), 'RPR%d' % n,
             note='sum_(k=0..%d) C(%d/2,k)*X^(%d-2k)*Zc^k, the polynomial prefix of (X^2+Zc)^(%d/2).'
                  % (ell, n, n, n))
    B.ident('I25.%02d' % (8 if n == 3 else 9), 'product_rule_prefix_n%d' % n, 'load-bearing', 'poly', 'RPR%d' % n,
            '2*X*(%s) - (%s) + (%s)*Zc**%d'
            % (S.sstr(S.diff(pre, S.Symbol('Zc'))), S.sstr(S.diff(pre, S.Symbol('X'))),
               S.sstr(S.binomial(S.Rational(n, 2), ell)), ell),
            '0',
            'Product rule for the binomial prefix at n=%d: 2*X*d(pre)/dZc - d(pre)/dX + C(%d/2,%d)*Zc^%d = 0.  '
            'With X = A, Zc = Bq this is why J(F,P%d) collapses to the displayed D%d.' % (n, n, ell, ell, n, n))
B.ident('I25.13', 'D3_formula', 'load-bearing', 'poly', 'RHI',
        'Dr_F*Dw_P3 - Dw_F*Dr_P3',
        '(3/8)*((Dr_Bq*Dw_Cq - Dw_Bq*Dr_Cq) - 2*(Dr_A*Dw_Sigma - Dw_A*Dr_Sigma))',
        'J(F,P3) = D3 = (3/8)*(J(Bq,Cq) - 2*J(A,Sigma)).')
B.ident('I25.14', 'D5_formula', 'load-bearing', 'poly', 'RHI',
        'Dr_F*Dw_P5 - Dw_F*Dr_P5',
        '(5/16)*((Dr_Bq*Dw_Q3 - Dw_Bq*Dr_Q3) - 2*(Dr_A*Dw_S3 - Dw_A*Dr_S3))',
        'J(F,P5) = D5 = (5/16)*(J(Bq,Q3) - 2*J(A,S3)).')
B.ident('I25.15', 'D3_rows', 'load-bearing', 'poly', 'RHI',
        'Dr_F*Dw_P3 - Dw_F*Dr_P3',
        'D3_row4*w**4 + D3_row3*w**3 + D3_row2*w**2 + D3_row1*w + D3_row0',
        'deg_w J(F,P3) <= 4: all chart rows above w^4 vanish identically.')
B.ident('I25.16', 'D5_rows', 'load-bearing', 'poly', 'RHI',
        'Dr_F*Dw_P5 - Dw_F*Dr_P5',
        'D5_row4*w**4 + D5_row3*w**3 + D5_row2*w**2 + D5_row1*w + D5_row0',
        'deg_w J(F,P5) <= 4: chart rows w^5..w^20 of the (2,5) system vanish identically, so the '
        'high-row subsystem is completely solved by G = P5 + lambda3*P3 + lambda1*A + poly(F).')
B.ident('I25.17', 'residual_system_shape', 'load-bearing', 'poly', 'RHI',
        'Dr_F*(Dw_P5 + lambda3*Dw_P3 + lambda1*Dw_P1)'
        ' - Dw_F*(Dr_P5 + lambda3*Dr_P3 + lambda1*Dr_P1)',
        '(Dr_F*Dw_P5 - Dw_F*Dr_P5) + lambda3*(Dr_F*Dw_P3 - Dw_F*Dr_P3)'
        ' - lambda1*(Dr_A*Dw_Bq - Dw_A*Dr_Bq)',
        'J(F,G) = D5 + lambda3*D3 - lambda1*J(A,Bq); the residual (2,5) system is this plus kappa*w = 0.')
B.define('P5shift', ex(H.P[5].subs(U, U + S.Symbol('delta')) - H.P[5]), 'RHI',
         note='P5(U -> U+delta) - P5, i.e. the effect of the constant target translation F -> F+delta.')
B.ident('I25.18', 'target_translation_n5', 'load-bearing', 'poly', 'RHI',
        'P5shift', '(5/2)*delta*P3 + (15/8)*delta**2*A',
        'The constant target translation F -> F + delta maps P5 to P5 + (5/2)*delta*P3 + (15/8)*delta^2*A, '
        'so lambda3 can be removed with no zero stratum lost (lambda1 changes by -3*lambda3^2/10).')


# ================================================================= stage 2: tails
info = {n: tail_definitions(B, n) for n in (1, 3, 5)}
idx = 19
for n in (1, 3, 5):
    lhs, rhsname = tail_bridge(B, n, info[n])
    B.ident('I25.%02d' % idx, 'tail_bridge_n%d' % n, 'load-bearing', 'rat', 'RHI',
            lhs, rhsname,
            'r^4*w^6*(J(F,P%d) + J(F,L%d)) equals the stored remainder, whose w-degree is <= 5; '
            'equivalently every nonnegative w-row of J(F,P%d) + J(F,L%d) cancels, i.e. '
            'J(F,G) = -J(F,L) on the rows that the chart system sees.' % (n, n, n, n))
    idx += 1
    B.ident('I25.%02d' % idx, 'tail_bridge_degree_n%d' % n, 'load-bearing', 'support', 'RHI',
            rhsname, None, 'deg_w of the stored tail remainder at n=%d is <= 5.' % n,
            weights={'w': 1}, bound=5)
    idx += 1

# generic rational-Euler rows -------------------------------------------------
R2E = ['r', 'w', 'a0', 'a1', 'a2', 'b0', 'b1', 'b2'] + ['c%d' % i for i in range(1, 6)] \
    + ['da0', 'da1', 'da2', 'db0', 'db1', 'db2'] + ['dc%d' % i for i in range(1, 6)] \
    + ['Cint', 'kappa']
B.ring('R2E', R2E,
       dict([('r', '1'), ('w', '0'), ('Cint', '0'), ('kappa', '0')]
            + [(x, 'd' + x) for x in ('a0', 'a1', 'a2', 'b0', 'b1', 'b2')]
            + [('c%d' % i, 'dc%d' % i) for i in range(1, 6)]),
       'Generic ring for the four rational Euler row reductions: F = Af^2 + b2*w^2 + b1*w + b0 with '
       'Af = -r*w^3 + a2*w^2 + a1*w + a0, and the Laurent tail L = sum_(i=1..5) c_i*w^(-i).  '
       'Nothing about the concrete (2,n) coefficients enters here.')
a0s, a1s, a2s, b0s, b1s, b2s = S.symbols('a0 a1 a2 b0 b1 b2')
da0s, da1s, da2s, db0s, db1s, db2s = S.symbols('da0 da1 da2 db0 db1 db2')
cc_ = S.symbols('c1:6'); dcc_ = S.symbols('dc1:6')
Cint, kap_ = S.symbols('Cint kappa')
Af = -r * w**3 + a2s * w**2 + a1s * w + a0s
Ff = Af**2 + b2s * w**2 + b1s * w + b0s
Lf = sum(cc_[i - 1] / w**i for i in range(1, 6))
DE = lambda x: (S.diff(x, r)
                + sum(S.diff(x, v) * dv for v, dv in
                      ((a0s, da0s), (a1s, da1s), (a2s, da2s), (b0s, db0s), (b1s, db1s), (b2s, db2s))
                      + tuple(zip(cc_, dcc_))))
Jf = -(DE(Ff) * S.diff(Lf, w) - S.diff(Ff, w) * DE(Lf))
Jhat = S.expand(S.cancel(S.together(S.expand(w**6 * Jf))))
assert not S.fraction(S.together(Jhat))[1].free_symbols
B.define('Ff', ex(Ff), 'R2E')
B.define('Dr_Ff', ex(DE(Ff)), 'R2E', kind='derivative', of='Ff', wrt='r')
B.define('Dw_Ff', ex(S.diff(Ff, w)), 'R2E', kind='derivative', of='Ff', wrt='w')
B.define('Jhat', ex(Jhat), 'R2E',
         note='w^6 * (-J(Ff, L)) with L = sum c_i*w^(-i); a polynomial, w-degree 10.')
Lstr = ' + '.join('c%d/w**%d' % (i, i) for i in range(1, 6))
dLstr = ' + '.join('dc%d/w**%d' % (i, i) for i in range(1, 6))
dwLstr = ' + '.join('(-%d)*c%d/w**%d' % (i, i, i + 1) for i in range(1, 6))
B.ident('I25.%02d' % idx, 'Jhat_definition', 'load-bearing', 'rat', 'R2E',
        '-w**6*(Dr_Ff*(%s) - Dw_Ff*(%s))' % (dwLstr, dLstr), 'Jhat',
        'The stored polynomial Jhat is w^6*(-J(Ff,L)) for the generic tail L.')
idx += 1
rows = {i: ex(S.Poly(Jhat, w).nth(i)) for i in range(S.Poly(Jhat, w).degree() + 1)}
B.ident('I25.%02d' % idx, 'row4_rational_euler', 'load-bearing', 'coeff', 'R2E',
        'Jhat', '2*r*(3*r*dc1 + c1)',
        'Chart row w^4: [w^4](-J(F,L)) = 2*r*(3*r*t1'"'"' + t1).  The homogeneous solutions are '
        'multiples of r^(-1/3), so a rational t1 must vanish.',
        coeff_var='w', coeff_power=10)
idx += 1
B.ident('I25.%02d' % idx, 'row3_rational_euler', 'load-bearing', 'coeff', 'R2E',
        'Jhat', '2*r*(3*r*dc2 + 2*c2)',
        'Chart row w^3 after t1 = 0: [w^3](-J(F,L)) = 2*r*(3*r*t2'"'"' + 2*t2); homogeneous '
        'solutions are multiples of r^(-2/3), so a rational t2 must vanish.',
        subs={'c1': '0', 'dc1': '0'}, coeff_var='w', coeff_power=9)
idx += 1
B.ident('I25.%02d' % idx, 'row2_first_integral', 'load-bearing', 'coeff', 'R2E',
        'Jhat', '6*r*(c3 + r*dc3)',
        'Chart row w^2 after t1 = t2 = 0: [w^2](-J(F,L)) = 6*r*d(r*t3)/dr, so r*t3 = C is a '
        'genuine integration constant (possibly zero) and is retained.',
        subs={'c1': '0', 'dc1': '0', 'c2': '0', 'dc2': '0'}, coeff_var='w', coeff_power=8)
idx += 1
B.ident('I25.%02d' % idx, 'row1_inhomogeneous_euler', 'load-bearing', 'coeff', 'R2E',
        'r**2*Jhat', '6*r**4*dc4 + 8*r**3*c4 + 4*Cint*r*a2 - 6*Cint*r**2*da2',
        'Chart row w^1 after t1 = t2 = 0 and r*t3 = C: r^2*[w^1](-J(F,L)) = '
        '6*r^4*t4'"'"' + 8*r^3*t4 + 4*C*r*a2 - 6*C*r^2*a2'"'"'.',
        subs={'c1': '0', 'dc1': '0', 'c2': '0', 'dc2': '0',
              'c3': 'Cint/r', 'dc3': '-Cint/r**2'}, coeff_var='w', coeff_power=7)
idx += 1
B.ident('I25.%02d' % idx, 'row1_unique_rational_solution', 'load-bearing', 'rat', 'R2E',
        '6*r**2*(Cint*da2/r**2 - 2*Cint*a2/r**3 + kappa/(2*r**2))'
        ' + 8*r*(Cint*a2/r**2 - kappa/(2*r)) + 4*Cint*a2/r - 6*Cint*da2', '-kappa',
        'Row 1 equals -kappa exactly for t4 = C*a2/r^2 - kappa/(2*r); the homogeneous solutions '
        'are multiples of r^(-4/3), so this rational solution is unique.')
idx += 1

# N_i ------------------------------------------------------------------------
N5 = H.numerators(5)
for i, val in enumerate(N5, 1):
    B.define('N%d_5' % i, ex(val), 'RHI',
             note='numerator equation N_%d of the (2,5) system.' % i)
csx = lambda i: '((%s) + lambda1*(%s))' % (tail_expr(info[5], i), tail_expr(info[1], i))
for i in range(1, 6):
    terms = ['-r*%s' % csx(i)]
    for coef, j in (('A2', i - 1), ('A1', i - 2), ('A0', i - 3)):
        if j >= 1:
            terms.append('%s*%s' % (coef, csx(j)))
    B.ident('I25.%02d' % idx, 'numerator_N%d_definition' % i, 'load-bearing', 'rat', 'RHI',
            ' + '.join(terms), 'N%d_5' % i,
            'N_%d = -r*c_%d + A2*c_%d + A1*c_%d + A0*c_%d with c_i = t_i(F^(5/2)) + lambda1*t_i(F^(1/2)); '
            'polynomial after K + A2*W = r*Y.' % (i, i, i - 1, i - 2, i - 3))
    idx += 1
B.ring('R2N', ['r', 'a2', 'da2', 'a1', 'a0', 'Cint', 'kappa'], {'r': '1', 'a2': 'da2'},
       'Translation of the four surviving tail values into the numerator equations N_i.')
B.ident('I25.%02d' % idx, 'N3_equals_minus_C', 'load-bearing', 'rat', 'R2N',
        '-r*(Cint/r) + a2*0 + a1*0', '-Cint',
        'With t1 = t2 = 0 and t3 = C/r the third numerator equation reads N_3 = -C.')
idx += 1
B.ident('I25.%02d' % idx, 'N4_equals_half_kappa', 'load-bearing', 'rat', 'R2N',
        '-r*(Cint*a2/r**2 - kappa/(2*r)) + a2*(Cint/r) + a1*0 + a0*0', 'kappa/2',
        'With t3 = C/r and t4 = C*a2/r^2 - kappa/(2*r) the fourth numerator equation reads N_4 = kappa/2.')
idx += 1

# ================================================== stage 3: the (2,5) endgame
B.ident('I25.%02d' % idx, 'N4_has_the_W_factor', 'load-bearing', 'poly', 'RHI',
        'N4_5',
        '-(5*W/64)*(r*A0*W**3 - A1*A2*W**3 + 4*r*A1*W**2*Y - 2*A2*U*W**2 + 6*r*U*W*Y + 2*r**2*Y**3)',
        'The fourth numerator equation of the (2,5) system carries an explicit factor W.  Since '
        'N_4 = kappa/2 != 0, W is a nonzero constant; the stratum W = 0 is excluded here, not saturated away.')
idx += 1

R25s = ['r', 'A0', 'A2', 'z', 'q', 'T', 'ell', 'X', 'hh', 'cc', 'T0', 'T1', 'X0', 'X1']
B.ring('R25s', R25s, {'r': '1'},
       'Shifted (2,5) ring.  After w -> w + Y/z the data are A = -r*w^3 + A2*w^2 + A1*w + A0 and '
       'B = z*(r*w^2 - A2*w + q) (that is Y = 0, W = z, U = z*q), with T = A1 + 2*q and '
       'lambda1 = ell*z^2.  All of A0, A2, q, T are polynomials in r.')
zs, qs, Ts, ells, Xs, hhs, ccs = S.symbols('z q T ell X hh cc')
SUB = {'Y': '0', 'W': 'z', 'U': 'z*q', 'A1': 'T - 2*q', 'lambda1': 'ell*z**2'}
subm = {Y: 0, W: zs, U: zs * qs, A1: Ts - 2 * qs, S.Symbol('lambda1'): ells * zs**2}
Ns = [ex(N5[i].subs(subm, simultaneous=True)) for i in range(5)]
for i in (1, 2, 4):
    B.define('N%ds' % i, Ns[i - 1], 'R25s',
             note='N_%d of the (2,5) system in the shifted variables.' % i)
E1c = -40 * A0 * A2 + 40 * Ts**2 - 40 * Ts * qs + 40 * qs**2 - 5 * zs * r + 64 * ells
E2c = 8 * A0 * (2 * Ts - qs) + A2 * zs
B.define('E1c', ex(E1c), 'R25s')
B.define('E2c', ex(E2c), 'R25s')
FinalNum = ex(40 * zs * hhs * (3 * Ts**2 - 2 * Ts * Xs + Xs**2) + 320 * hhs**3 * Xs
              + 64 * zs * hhs * ells - 5 * zs**2 * ccs)
B.define('FinalNum', FinalNum, 'R25s',
         note='40*z*hh*(3*T^2 - 2*T*X + X^2 + 8*hh^2*X/z + 8*ell/5 - z*cc/(8*hh)), the cleared '
              'final obstruction equation.')

for i in (1, 2, 4):
    B.ident('I25.%02d' % idx, 'shift_bridge_N%d' % i, 'load-bearing', 'poly', 'RHI',
            'N%d_5' % i, 'N%ds' % i,
            'N_%d of the (2,5) system under the shift substitution (Y = 0, W = z, U = z*q, '
            'A1 = T - 2*q, lambda1 = ell*z^2).' % i,
            subs=SUB, subs_ring='R25s')
    idx += 1
B.ident('I25.%02d' % idx, 'shifted_N1', 'load-bearing', 'poly', 'R25s',
        'N1s', 'z**3*r*E1c/128',
        'Shifted N_1 = (z^3*r/128)*(-40*A0*A2 + 40*T^2 - 40*T*q + 40*q^2 - 5*z*r + 64*ell).')
idx += 1
B.ident('I25.%02d' % idx, 'shifted_N2_modulo_N1', 'load-bearing', 'rat', 'R25s',
        'N2s + A2*N1s/r', '5*z**3*r*E2c/128',
        'Shifted N_2 modulo N_1: (5*z^3*r/128)*(8*A0*(2*T-q) + A2*z).  With N_1 = N_2 = 0 this gives '
        'A2*z = -8*A0*X where X = 2*T - q.')
idx += 1
B.ident('I25.%02d' % idx, 'shifted_N4', 'load-bearing', 'poly', 'R25s',
        'N4s', '-(5*z**4/64)*(r*A0 - A2*T)',
        'Shifted N_4 = -(5*z^4/64)*(r*A0 - A2*T); N_4 = kappa/2 is a nonzero constant.')
idx += 1
B.ident('I25.%02d' % idx, 'nonzero_constant_factorization', 'load-bearing', 'rat', 'R25s',
        '(r*A0 - A2*T) - A0*(r + 8*T*X/z) + T*(A2*z + 8*A0*X)/z', '0',
        'Substituting A2*z = -8*A0*X turns N_4 into A0*(r + 8*T*X/z) = constant != 0.  Hence A0 = hh '
        'is a nonzero constant and T*X = (z/8)*(cc/hh - r) is a polynomial of degree exactly one.')
idx += 1
B.ident('I25.%02d' % idx, 'final_degree_obstruction', 'load-bearing', 'rat', 'R25s',
        'E1c', 'FinalNum/(z*hh)',
        'Reducing N_1 = 0 by q = 2*T - X, A0 = hh, A2 = -8*hh*X/z and r = cc/hh - 8*T*X/z gives '
        '3*T^2 - 2*T*X + X^2 + 8*hh^2*X/z + 8*ell/5 - z*cc/(8*hh) = 0.',
        subs={'q': '2*T - X', 'A0': 'hh', 'A2': '-8*hh*X/z', 'r': 'cc/hh - 8*T*X/z'},
        subs_ring='R25s')
idx += 1
B.ident('I25.%02d' % idx, 'final_case_T_constant', 'load-bearing', 'coeff', 'R25s',
        'FinalNum', '40*z*hh*X1**2',
        'Case T constant, X = X0 + X1*r linear: the r^2 coefficient of the final equation is '
        'X1^2 (times the nonzero normalization 40*z*hh), which cannot vanish.',
        subs={'T': 'T0', 'X': 'X0 + X1*r'}, subs_ring='R25s', coeff_var='r', coeff_power=2)
idx += 1
B.ident('I25.%02d' % idx, 'final_case_X_constant', 'load-bearing', 'coeff', 'R25s',
        'FinalNum', '120*z*hh*T1**2',
        'Case X constant, T = T0 + T1*r linear: the r^2 coefficient is 3*T1^2 (times 40*z*hh), '
        'which cannot vanish either.  This is the terminal contradiction of the (2,5) certificate.',
        subs={'X': 'X0', 'T': 'T0 + T1*r'}, subs_ring='R25s', coeff_var='r', coeff_power=2)
idx += 1

B.renumber('I25.')

# ================================================================ side conditions
B.side('S25.1', 'high_row_exhaustiveness',
       'Every solution of the (2,5) top data, degree budget, descent and chart rows w^5..w^20 is '
       'G = P5 + lambda3*P3 + lambda1*A + (arbitrary polynomial in F).',
       'An induction on the highest nonvanishing row of a difference of two solutions (the (2,3) '
       'note, "Why the compact parametrization is exhaustive" and "Higher-pair outcome"); a '
       'quantified statement about all solutions, not one polynomial identity.  I25.16 and I25.17 '
       'verify that the displayed family does solve those rows.',
       B.bids('D5_rows', 'residual_system_shape'))
B.side('S25.2', 'euler_homogeneous_solutions_are_not_rational',
       'The homogeneous solutions of 3*r*u\' + u = 0, 3*r*u\' + 2*u = 0 and 3*r*u\' + 4*u = 0 are '
       'multiples of r^(-1/3), r^(-2/3), r^(-4/3) and are not rational functions of r.',
       'A statement about the solution set of a linear ODE over C(r); it turns the row identities '
       'I25.31, I25.32, I25.34 into "t1 = 0", "t2 = 0", "t4 = C*a2/r^2 - kappa/(2r)".  Row w^2 is '
       'the one exact integration and keeps the constant C.',
       B.bids('row4_rational_euler', 'row3_rational_euler', 'row2_first_integral',
              'row1_inhomogeneous_euler', 'row1_unique_rational_solution'))
B.side('S25.3', 'polynomial_w_shift_is_a_bijection',
       'w -> w + Y/z is an invertible change of the residual system; rows w^4..w^1 are unchanged and '
       'the right-hand side is transported to -kappa*(w + L).  It is not claimed to preserve the '
       'descent ring.',
       'A statement about a change of coordinates on the whole parameter space, verified by the '
       'coefficient bijection rather than by one identity.  In the (2,7) file the analogous shift '
       'w_old = w + r is given in full by explicit coefficient identities.',
       [])
B.side('S25.4', 'fixed_system_hypotheses',
       'deg W <= 4, deg Y <= 5, deg U <= 7 and the seven A parameters, together with the top data '
       'and the leading forms r^2*(r-w)^6, r^5*(r-w)^15 at (p,q) = (32,80).',
       'Support and degree data of the unknowns, imported from the literal-chart corner theorem '
       '(chart-polygon-consequences.md sections 1-3); not identities.',
       [])
B.side('S25.5', 'kappa_nonzero',
       'kappa != 0.  Through I25.35 and I25.49 it forces N_4 = kappa/2 != 0, hence W = z != 0, '
       'hh != 0 and cc != 0.',
       'An inequation; in the (2,5) chain it is used as a nonvanishing hypothesis on explicit '
       'factors rather than discharged by a Rabinowitsch certificate (unlike the (2,3) case, '
       'where I23.19 does discharge it).',
       B.bids('N4_has_the_W_factor', 'nonzero_constant_factorization'))
B.side('S25.6', 'degree_one_product_case_split',
       'T*X is a polynomial of degree exactly one, so either T is a nonzero constant and X is '
       'linear, or X is a nonzero constant and T is linear.',
       'An exhaustive case split by degree in Q[r]; the two cases are then closed by the coefficient '
       'identities I25.51 and I25.52.  Degree arguments are not expansion identities.',
       B.bids('nonzero_constant_factorization', 'final_case_T_constant', 'final_case_X_constant'))
B.side('S25.7', 'nonvanishing_of_the_leading_squares',
       'In case T constant the linear X has X1 != 0, and in case X constant the linear T has T1 != 0; '
       'over a field of characteristic zero X1^2 != 0 and 3*T1^2 != 0.',
       'A nonvanishing statement in characteristic zero attached to the case split, not an identity.',
       B.bids('final_case_T_constant', 'final_case_X_constant'))

roles = {}
for it in B.data['identities']:
    roles.setdefault(it['role'], []).append(it['id'])
B.dependency(
    'The finite (2,5) chart system with kappa != 0 is empty.  The terminal identities are '
    + ' and '.join(B.bids('final_case_T_constant', 'final_case_X_constant'))
    + ': in both branches of the final degree-one case split the r^2 coefficient of the last '
      'equation is a nonzero square.',
    roles.get('load-bearing', []), roles.get('auxiliary', []),
    [
        {'step': 1, 'identities': B.bids('descent_gives_polynomial_Y', 'R2_equals_r_times_Ep', 'square_root_parametrization'),
         'what': 'F = A^2 + Bq in the descent ring; K + A2*W = r*Y and R2 = r*E are polynomial.'},
        {'step': 2, 'identities': B.bids('quotient_Cq', 'sigma_rows', 'quotient_Q3', 'quotient_Q3_remainder_degree'),
         'what': 'The Euclidean quotients Cq = [Bq^2/A]_+ and Q3 = [Bq^3/A]_+ with remainders of w-degree <= 2.'},
        {'step': 3, 'identities': B.bpre('product_rule_prefix') + B.bids('D3_formula', 'D5_formula', 'D3_rows', 'D5_rows', 'residual_system_shape'),
         'what': 'P3 and P5 are the polynomial prefixes; J(F,P3) = D3, J(F,P5) = D5, both of w-degree <= 4, '
                 'so chart rows w^5..w^20 vanish identically and only rows w^4..w^0 remain.'},
        {'step': 4, 'identities': B.bids('target_translation_n5'),
         'what': 'The constant target translation removes lambda3 without losing any zero stratum.'},
        {'step': 5, 'identities': B.bpre('tail_bridge'),
         'what': 'J(F,G) = -J(F,L) on every nonnegative w-row, where L is the Laurent tail of Phi.'},
        {'step': 6, 'identities': B.bids('Jhat_definition', 'row4_rational_euler', 'row3_rational_euler',
                                         'row2_first_integral', 'row1_inhomogeneous_euler',
                                         'row1_unique_rational_solution')
                                 + B.bpre('numerator_N')
                                 + B.bids('N3_equals_minus_C', 'N4_equals_half_kappa'),
         'what': 'Rows w^4..w^1 are the rational Euler equations; with side condition S25.2 they give '
                 't1 = t2 = 0, r*t3 = C and t4 = C*a2/r^2 - kappa/(2*r), i.e. N_1 = N_2 = 0, N_3 = -C, N_4 = kappa/2.'},
        {'step': 7, 'identities': B.bids('N4_has_the_W_factor'),
         'what': 'N_4 carries the factor W, so W = z is a nonzero constant (the W = 0 stratum is excluded, not saturated).'},
        {'step': 8, 'identities': B.bpre('shift_bridge') + B.bids('shifted_N1', 'shifted_N2_modulo_N1', 'shifted_N4'),
         'what': 'After the shift, N_1, N_2 and N_4 take the displayed closed forms; N_2 gives A2*z = -8*A0*X.'},
        {'step': 9, 'identities': B.bids('nonzero_constant_factorization', 'final_degree_obstruction'),
         'what': 'N_4 nonzero constant forces A0 = hh constant and T*X of degree exactly one.'},
        {'step': 10, 'identities': B.bids('final_case_T_constant', 'final_case_X_constant'),
         'what': 'Reduced N_1 has a nonzero r^2 coefficient in both branches of the case split: contradiction.'},
    ])
B.lean([
    '/-',
    'Lean-syntax sketch for the (2,5) chart-system certificate (T5 extraction).',
    'All identities are polynomial or rational-function identities over Q in the variables of',
    'their ring, closed by `ring` (or `field_simp; ring` for the `rat` kind) after the stored',
    'definitions are unfolded.  The r-derivative of a coefficient function is an independent',
    'variable dA0, dA1, ... , so no calculus appears in the Lean statements.',
    '-/',
    '',
    '-- variable (r w A0 A1 A2 W Y U dA0 dA1 dA2 dW dY dU lambda1 lambda3 lambda5 kappa delta : Q)',
    '-- noncomputable def Kd : Q := r*Y - A2*W          -- descent',
    '-- noncomputable def A  : Q := <definitions["A"].expanded>',
    '-- ... (each `definitions` entry becomes one `def`, already fully expanded)',
    '--',
    '-- Typical row identity (I25.14):',
    '--   example : Dr_F*Dw_P5 - Dw_F*Dr_P5',
    '--       = (5/16)*((Dr_Bq*Dw_Q3 - Dw_Bq*Dr_Q3) - 2*(Dr_A*Dw_S3 - Dw_A*Dr_S3)) := by',
    '--     simp only [defs]; ring',
    '--',
    '-- Terminal identities (I25.51, I25.52), after the shift and the case split:',
    '--   example (z hh X1 T0 X0 : Q) :',
    '--     coeff 2 (FinalNum[T := T0, X := X0 + X1*r]) = 40*z*hh*X1^2 := by ring',
    '--   example (z hh T1 T0 X0 : Q) :',
    '--     coeff 2 (FinalNum[X := X0, T := T0 + T1*r]) = 120*z*hh*T1^2 := by ring',
    '--',
    '-- Per-identity sketches are in the `lean` field of each entry of `identities`.',
])
print(B.dump(OUT))
