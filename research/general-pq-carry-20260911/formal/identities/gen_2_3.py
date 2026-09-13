import sys, math
sys.path.insert(0, '/tmp/claude-1000/-home-ert-proj-jc2/1921d3ff-205c-4b94-934e-be184602f9d8/scratchpad/opus-T5')
import sympy as S
from builder import Builder
from common import r, w, A0, A1, A2, W, K, U, dA0, dA1, dA2, dW, dK, dU, make_D, make_jac, ex

OUT = '/tmp/claude-1000/-home-ert-proj-jc2/1921d3ff-205c-4b94-934e-be184602f9d8/scratchpad/opus-T5/identities_2_3.json'

D = make_D(((A0, dA0), (A1, dA1), (A2, dA2), (W, dW), (K, dK), (U, dU)))
jac = make_jac(D)

B = Builder(
    '(m,n)=(2,3)',
    'Chart-system emptiness certificate at (m,n)=(2,3), degrees (p,q)=(8,12) in the cubic chart',
    {'note': 'research/general-pq-carry-20260911/chart-system-two-three-certificate.md',
     'reproducer': 'research/general-pq-carry-20260911/solve_chart_system_two_three.py',
     'reproducer_sha256': '5a9c883696acb179991e2ca4384b47823770f9fbff85e72e84c76f9ca22861fc',
     'reproducer_modes_replayed': '--all (exit 0, 14.26 s, 61 PASS lines, CERTIFICATE23 PASS 25 checks)',
     'polygon_note': 'research/general-pq-carry-20260911/chart-polygon-consequences.md',
     'repository_commit': 'd7aef41 (branch chris)'},
    'The finite literal cubic-chart system r=x*y^3-c*y, w=1/y at d=4 with m=2, n=3, '
    'c=lambda_0=1, J_(r,w)(F,G)=-kappa*w.  Emptiness for kappa!=0 at that fixed system only.')

B.conventions({
    'chart': 'r = x*y^3 - c*y, w = 1/y, x = w^2*(c+r*w); c = lambda_0 = 1 after the diagonal normalization.',
    'jacobian': 'J(X,Y) = D(X)*dY/dw - dX/dw*D(Y) where D is the total r-derivative.',
    'derivation': 'Coefficient functions A0(r),A1(r),A2(r),W(r),K(r),U(r) are ring variables; '
                  'their r-derivatives are the independent ring variables dA0,...,dU.  '
                  'D(X) = dX/dr + sum_v (dX/dv)*dv.  Every identity below is then a polynomial '
                  'identity over Q in the listed variables and needs no calculus to check.',
    'row_convention': 'J_s denotes the coefficient of w^s.  The chart system is J_s = 0 for s != 1 and J_1 = -kappa.',
    'descent': 'Descent condition (D): the weight -h part of a chart polynomial H is w^h*phi_h(r*w) '
               'with (t+c)^ceil(h/2) | phi_h(t).  With c=1 this is divisibility by (t+1)^ceil(h/2).',
})

# ---------------------------------------------------------------- ring R23
R23 = ['r', 'w', 'A0', 'A1', 'A2', 'W', 'K', 'U',
       'dA0', 'dA1', 'dA2', 'dW', 'dK', 'dU']
B.ring('R23', R23,
       {'r': '1', 'w': '0', 'A0': 'dA0', 'A1': 'dA1', 'A2': 'dA2',
        'W': 'dW', 'K': 'dK', 'U': 'dU'},
       'Generic-coefficient ring of the (2,3) certificate (note section 3, reproducer certificate23()).')

Ae = -r * w**3 + A2 * w**2 + A1 * w + A0
Be = r * W * w**2 + K * w + U
Cqe = -r * W**2 * w - 2 * W * K - A2 * W**2
Fe = ex(Ae**2 + Be)
Ge = ex(Ae**3 + S.Rational(3, 2) * Ae * Be + S.Rational(3, 8) * Cqe)
R2e = (K + A2 * W)**2 + r * W * (2 * U + A1 * W)
R1e = r * A0 * W**2 + A1 * A2 * W**2 + 2 * A1 * W * K + 2 * K * U
R0e = U**2 + A0 * A2 * W**2 + 2 * A0 * W * K
Sige = R2e * w**2 + R1e * w + R0e
Dcpe = W**2 * (3 * K + 2 * A2 * W)
Phi2e = 6 * D(R0e) - D(r * W**3)

B.define('A', Ae, 'R23', note='w-polynomial square root of F through row w^0; A3=-r is forced.')
B.define('Bq', Be, 'R23', note='remainder F-A^2, w-degree <=2; descent forces B2=r*W and B1=K=W(0)+r*V.')
B.define('Cq', Cqe, 'R23', note='polynomial part in w of B^2/A.')
B.define('F', Fe, 'R23', note='F = A^2 + Bq.')
B.define('G', Ge, 'R23', note='G = A^3 + (3/2)*A*Bq + (3/8)*Cq (beta absorbed into Bq by a target translation).')
B.define('R2', R2e, 'R23')
B.define('R1', R1e, 'R23')
B.define('R0', R0e, 'R23')
B.define('Sigma', Sige, 'R23', note='Sigma = Bq^2 - A*Cq = R2*w^2 + R1*w + R0.')
B.define('Dcp', Dcpe, 'R23', note='the constant-product expression W^2*(3K+2*A2*W) of row 1.')
B.define('Phi2', Phi2e, 'R23', note='the first-integral expression 6*D(R0) - D(r*W^3) of row 2.')

for nm, e_ in [('A', Ae), ('Bq', Be), ('Cq', Cqe), ('F', Fe), ('G', Ge), ('Sigma', Sige)]:
    B.define('Dr_' + nm, D(e_), 'R23', kind='derivative', of=nm, wrt='r')
    B.define('Dw_' + nm, S.diff(e_, w), 'R23', kind='derivative', of=nm, wrt='w')
for nm, e_ in [('R2', R2e), ('R1', R1e), ('R0', R0e), ('Dcp', Dcpe)]:
    B.define('Dr_' + nm, D(e_), 'R23', kind='derivative', of=nm, wrt='r')

JFG = jac(Fe, Ge)
assert S.degree(JFG, w) == 4
Jrows = [ex(S.Poly(JFG, w).nth(i)) for i in range(5)]
for i, e_ in enumerate(Jrows):
    B.define('J%d' % i, e_, 'R23', note='coefficient of w^%d in J(F,G).' % i)

REDe = ex(S.Rational(3, 8) * (jac(Be, Cqe) + 2 * S.diff(Ae, w) * D(R0e)))
REDrows = [ex(S.Poly(REDe, w).nth(i)) for i in range(S.Poly(REDe, w).degree() + 1)]
for i, e_ in enumerate(REDrows):
    B.define('Jred%d' % i, e_, 'R23',
             note='coefficient of w^%d in (3/8)*(J(Bq,Cq) + 2*(dA/dw)*D(R0)).' % i)

# ---------------------------------------------------------------- identities
B.ident('I23.01', 'square_root_parametrization', 'load-bearing', 'poly', 'R23',
        'A**2 + Bq', 'F',
        'F = A^2 + Bq with deg_w A = 3, deg_w Bq <= 2 (note section 1).',
        note='Exhaustiveness of this parametrization is side condition S23.1.')
B.ident('I23.02', 'euclidean_remainder_in_w', 'load-bearing', 'poly', 'R23',
        'Bq**2 - A*Cq', 'Sigma',
        'Bq^2 - A*Cq = Sigma = R2*w^2 + R1*w + R0, i.e. Cq = [Bq^2/A]_+ with remainder of w-degree <= 2.')
B.ident('I23.03', 'sigma_row_decomposition', 'load-bearing', 'poly', 'R23',
        'Sigma', 'R2*w**2 + R1*w + R0',
        'Sigma splits into the three named rows R2, R1, R0.')
B.ident('I23.04', 'residual_identity', 'load-bearing', 'poly', 'R23',
        'Dr_F*Dw_G - Dw_F*Dr_G',
        '(3/8)*((Dr_Bq*Dw_Cq - Dw_Bq*Dr_Cq) - 2*(Dr_A*Dw_Sigma - Dw_A*Dr_Sigma))',
        'J(F,G) = (3/8)*(J(Bq,Cq) - 2*J(A,Sigma)).  Certificate step 3.')
B.ident('I23.05', 'determinant_row_decomposition', 'load-bearing', 'poly', 'R23',
        'Dr_F*Dw_G - Dw_F*Dr_G',
        'J4*w**4 + J3*w**3 + J2*w**2 + J1*w + J0',
        'deg_w J(F,G) <= 4: rows w^5..w^14 of the chart system vanish identically for this G '
        '(certificate step 2, "top-down rows").')
B.ident('I23.06', 'row4_euler', 'load-bearing', 'poly', 'R23',
        'J4', '-(3/4)*(3*r*Dr_R2 - 2*R2)',
        'Row w^4: J_4 = -(3/4)*(3*r*R2'"'"' - 2*R2).')
B.ident('I23.07', 'row3_euler', 'load-bearing', 'poly', 'R23',
        'J3', '-(3/4)*(3*r*Dr_R1 - R1 + 2*dA2*R2 - 2*A2*Dr_R2)',
        'Row w^3: J_3 = -(3/4)*(3*r*R1'"'"' - R1 + 2*A2'"'"'*R2 - 2*A2*R2'"'"').')
B.ident('I23.08', 'reduction_modulo_R2_R1', 'load-bearing', 'poly', 'R23',
        'Dr_F*Dw_G - Dw_F*Dr_G',
        '(Jred2*w**2 + Jred1*w + Jred0)'
        ' - (3/4)*(Dr_A*(2*R2*w + R1) - Dw_A*(Dr_R2*w**2 + Dr_R1*w))',
        'J(F,G) = red - (3/4)*J(A, R2*w^2 + R1*w) with red = (3/8)*(J(Bq,Cq) + 2*(dA/dw)*D(R0)); '
        'so modulo R2 = R1 = 0 the determinant equals red.')
B.ident('I23.09', 'row2_first_integral', 'load-bearing', 'poly', 'R23',
        'Jred2', '-(3/8)*r*Phi2',
        'Row w^2 (reduced): [w^2]red = -(3/8)*r*(6*R0'"'"' - (r*W^3)'"'"').')
B.ident('I23.10', 'row1_constant_product', 'load-bearing', 'poly', 'R23',
        'Jred1', '(3*r*Dr_Dcp + Dcp)/8 + A2*Phi2/4',
        'Row w^1 (reduced): [w^1]red = (3*r*Dcp'"'"' + Dcp)/8 + A2*Phi2/4 with Dcp = W^2*(3K+2*A2*W).')

# ------------------------------------------------- forced stratum, ring R23f
R23f = ['r', 'a', 'b', 'd', 'z', 'kappa', 't0', 't1', 't2', 'eta']
B.ring('R23f', R23f, {'r': '1'},
       'Forced residual stratum after row 1: W = z is a nonzero constant, everything is an '
       'explicit polynomial in r with parameters a,b,d,z.')
ra, rb, rd, rz, rkap = S.symbols('a b d z kappa')
t0s, t1s, t2s, etas = S.symbols('t0 t1 t2 eta')
L = r + ra / 3
A2v = 3 * r * L - 1
A1v = -3 * r**3 + rb * r**2 + rd * r + ra
Kv = rz * (1 - 2 * r * L)
Uv = -rz * (A1v + r * L**2) / 2
A0v = L**2 - 2 * r * L**3 - A1v * L
Tv = A1v + 3 * r * L**2 - 2 * L
B.define('Lf', L, 'R23f', note='L = r + a/3, so A2 = 3*r*L - 1.')
B.define('A2f', A2v, 'R23f')
B.define('A1f', A1v, 'R23f')
B.define('Kf', Kv, 'R23f', note='forced by row 1 together with the descent value K(0)=W(0)=z.')
B.define('Uf', Uv, 'R23f', note='forced by R2 = 0.')
B.define('A0f', A0v, 'R23f', note='forced by R1 = 0.')
B.define('Tf', ex(Tv), 'R23f', note='T = A1 + 3*r*L^2 - 2*L.')
R2f = ex(R2e.subs({A2: A2v, A1: A1v, A0: A0v, W: rz, K: Kv, U: Uv}))
R1f = ex(R1e.subs({A2: A2v, A1: A1v, A0: A0v, W: rz, K: Kv, U: Uv}))
R0f = ex(R0e.subs({A2: A2v, A1: A1v, A0: A0v, W: rz, K: Kv, U: Uv}))
Dcpf = ex(Dcpe.subs({A2: A2v, W: rz, K: Kv}))
B.define('R2f', R2f, 'R23f')
B.define('R1f', R1f, 'R23f')
B.define('R0f', R0f, 'R23f')
B.define('Dcpf', Dcpf, 'R23f')
B.define('dR0f', ex(S.diff(R0f, r)), 'R23f', kind='derivative', of='R0f', wrt='r')
B.define('dTf', ex(S.diff(Tv, r)), 'R23f', kind='derivative', of='Tf', wrt='r')

B.ident('I23.11', 'forced_U_kills_R2', 'load-bearing', 'poly', 'R23f',
        'R2f', '0', 'R2 = 0 on the forced stratum: U = -(z/2)*(A1 + r*L^2).')
B.ident('I23.12', 'forced_A0_kills_R1', 'load-bearing', 'poly', 'R23f',
        'R1f', '0', 'R1 = 0 on the forced stratum: A0 = L^2 - 2*r*L^3 - A1*L.')
B.ident('I23.13', 'quadratic_T_formula', 'load-bearing', 'poly', 'R23f',
        'Tf', '(b + 2*a)*r**2 + (d + a**2/3 - 2)*r + a/3',
        'T = A1 + 3*r*L^2 - 2*L is the quadratic (b+2a)r^2 + (d+a^2/3-2)r + a/3.')
B.ident('I23.14', 'R0_is_the_forced_square', 'load-bearing', 'poly', 'R23f',
        'R0f', 'z**2*Tf**2/4',
        'R0 = (z^2/4)*(A1 + 3*r*L^2 - 2*L)^2 on the forced stratum.')
B.ident('I23.15', 'Dcp_equals_z_cubed', 'load-bearing', 'poly', 'R23f',
        'Dcpf', 'z**3',
        'Dcp = z^3 from literal descent (A2(0) = -1, K(0) = z); with Dcp = -8*kappa this gives kappa = -z^3/8.')
B.ident('I23.16', 'row2_final_obstruction', 'load-bearing', 'poly', 'R23f',
        '6*dR0f - z**3', 'z**2*(3*Tf*dTf - z)',
        'Row 2 (Phi2 = 0) on the forced stratum reads 6*R0'"'"' = z^3, i.e. 3*T*T'"'"' = z.')

# ---- residual coefficient equations and the Nullstellensatz certificate
Tp = t2s * r**2 + t1s * r + t0s
res = ex(3 * Tp * S.diff(Tp, r) - rz)
E0 = 3 * t0s * t1s - rz
E1 = 6 * t0s * t2s + 3 * t1s**2
E2 = 9 * t1s * t2s
E3 = 6 * t2s**2
E4 = etas * rz - 1
B.define('Tp', Tp, 'R23f', note='T written with indeterminate coefficients T = t2*r^2 + t1*r + t0.')
B.define('dTp', ex(S.diff(Tp, r)), 'R23f', kind='derivative', of='Tp', wrt='r')
B.define('E0', E0, 'R23f')
B.define('E1', E1, 'R23f')
B.define('E2', E2, 'R23f')
B.define('E3', E3, 'R23f')
B.define('E4', E4, 'R23f', note='eta*z - 1 encodes z != 0.')
B.ident('I23.17', 'residual_coefficient_equations', 'load-bearing', 'poly', 'R23f',
        '3*Tp*dTp - z', 'E0 + E1*r + E2*r**2 + E3*r**3',
        'The ODE 3*T*T'"'"' = z is equivalent to the four coefficient equations E0 = E1 = E2 = E3 = 0.')
z3cert = 9 * t0s**3 * t1s * E1 - 6 * t0s**4 * E2 - E0 * (9 * t0s**2 * t1s**2 + 3 * t0s * t1s * rz + rz**2)
assert ex(z3cert - rz**3) == 0
B.ident('I23.18', 'z_cubed_ideal_certificate', 'load-bearing', 'poly', 'R23f',
        '9*t0**3*t1*E1 - 6*t0**4*E2 - E0*(9*t0**2*t1**2 + 3*t0*t1*z + z**2)', 'z**3',
        'Explicit linear_combination certificate: z^3 lies in the ideal (E0,E1,E2); E3 is unnecessary.')
B.ident('I23.19', 'nullstellensatz_identity_one', 'load-bearing', 'poly', 'R23f',
        'eta**3*(9*t0**3*t1*E1 - 6*t0**4*E2 - E0*(9*t0**2*t1**2 + 3*t0*t1*z + z**2))'
        ' - E4*((eta*z)**2 + eta*z + 1)', '1',
        'The explicit Nullstellensatz identity 1 = sum c_i e_i over (E0,E1,E2,E4): the residual '
        'system with z != 0 is empty.  This is the terminal identity of the (2,3) certificate.')

# ---- Euler-operator kernels
R23e = ['r']
B.ring('R23e', R23e, {'r': '1'},
       'Q[r]: the Euler-operator identities behind the "no polynomial kernel" steps.')
idx = 20
for j in (0, 3, 6, 9):
    e_ = j // 3
    B.ident('I23.%02d' % idx, 'top_down_kernel_j%d' % j, 'load-bearing', 'poly', 'R23e',
            '2*%d*r*r**%d - 6*r**2*(%d*r**%d)' % (j, e_, e_, max(e_ - 1, 0)) if e_ > 0
            else '2*%d*r*1 - 6*r**2*0' % j,
            '0',
            'Kernel of the top-down operator 2*j*r - 6*r^2*d/dr at j=%d is spanned by r^%d '
            '(used for the three integration constants of G at j=6,3,0 and for G9=-r^3 at j=9).' % (j, e_))
    idx += 1
for i in range(7):
    B.ident('I23.%02d' % idx, 'euler_3rd_minus2_r%d' % i, 'load-bearing', 'poly', 'R23e',
            '3*r*(%d*r**%d) - 2*r**%d' % (i, max(i - 1, 0), i) if i > 0 else '3*r*0 - 2*r**0',
            '%d*r**%d' % (3 * i - 2, i),
            '(3*r*d/dr - 2)(r^%d) = %d*r^%d; 3i-2 never vanishes, so row 4 forces R2 = 0.' % (i, 3 * i - 2, i))
    idx += 1
for i in range(7):
    B.ident('I23.%02d' % idx, 'euler_3rd_minus1_r%d' % i, 'load-bearing', 'poly', 'R23e',
            '3*r*(%d*r**%d) - r**%d' % (i, max(i - 1, 0), i) if i > 0 else '3*r*0 - r**0',
            '%d*r**%d' % (3 * i - 1, i),
            '(3*r*d/dr - 1)(r^%d) = %d*r^%d; 3i-1 never vanishes, so row 3 forces R1 = 0.' % (i, 3 * i - 1, i))
    idx += 1
for i in range(5):
    B.ident('I23.%02d' % idx, 'euler_3rd_plus1_r%d' % i, 'load-bearing', 'poly', 'R23e',
            '3*r*(%d*r**%d) + r**%d' % (i, max(i - 1, 0), i) if i > 0 else '3*r*0 + r**0',
            '%d*r**%d' % (3 * i + 1, i),
            '(3*r*d/dr + 1)(r^%d) = %d*r^%d; 3i+1 never vanishes for i>=1, so row 1 forces Dcp '
            'to be the constant -8*kappa.' % (i, 3 * i + 1, i))
    idx += 1
print('base identities so far', len(B.data['identities']))

# ------------------------------------------------ descent, compact 26-parameter ring
tt = S.Symbol('t')
pa, pb, pd, pe, pf, pg, ph = S.symbols('a b d e f g h')
uu = S.symbols('u0:8'); vv = S.symbols('v0:6'); zz = S.symbols('z0:5')
R23c = ['r', 'w', 't', 'a', 'b', 'd', 'e', 'f', 'g', 'h'] \
    + ['u%d' % i for i in range(8)] + ['v%d' % i for i in range(6)] + ['z%d' % i for i in range(5)]
B.ring('R23c', R23c, {'r': '1'},
       'Compact 26-parameter presentation of F (note section 1): A has 7 and Bq has 19 free '
       'coefficients.  t = r*w is the chart-weight variable of the descent condition (D).')
Uc = sum(x * r**i for i, x in enumerate(uu))
Vc = sum(x * r**i for i, x in enumerate(vv))
Wc = sum(x * r**i for i, x in enumerate(zz))
Kc = zz[0] + r * Vc
A2c = 3 * r**2 + pa * r - 1
A1c = -3 * r**3 + pb * r**2 + pd * r + pa
A0c = r**4 + pe * r**3 + pf * r**2 + pg * r + ph
Acc = A0c + A1c * w + A2c * w**2 - r * w**3
Bcc = Uc + Kc * w + r * Wc * w**2
Cqcc = -r * Wc**2 * w - 2 * Wc * Kc - A2c * Wc**2
B.define('Ac', Acc, 'R23c', note='the 7-parameter A of the certificate (note section 1).')
B.define('Bqc', Bcc, 'R23c', note='the 19-parameter remainder Bq = U + (W(0)+r*V)*w + r*W*w^2.')
B.define('Cqc', Cqcc, 'R23c')
B.define('Fc', ex(Acc**2 + Bcc), 'R23c')

idx = 60
for name, Hx in (('Ac', Acc), ('Bqc', Bcc), ('Cqc', Cqcc)):
    Hp = S.Poly(S.expand(Hx), w)
    rows = [S.expand(Hp.nth(i)) for i in range(Hp.degree() + 1)]
    for hgt in range(1, len(rows)):
        phi = sum(S.Poly(rows[i + hgt], r).nth(i) * tt**i for i in range(len(rows) - hgt))
        phi = S.expand(phi)
        m = (hgt + 1) // 2
        if phi == 0:
            psi = S.S.Zero
        else:
            q, rem = S.div(S.Poly(phi, tt), S.Poly((tt + 1)**m, tt))
            assert rem.as_expr() == 0, (name, hgt, rem)
            psi = S.expand(q.as_expr())
        B.define('phi_%s_%d' % (name, hgt), phi, 'R23c',
                 note='weight -%d slice of %s: the coefficient polynomial phi_%d(t) with t=r*w.' % (hgt, name, hgt))
        B.ident('I23.%02d' % idx, 'descent_%s_h%d' % (name, hgt), 'load-bearing', 'poly', 'R23c',
                'phi_%s_%d' % (name, hgt), '(t+1)**%d*(%s)' % (m, S.sstr(psi)),
                'Descent (D) for %s at weight -%d: (t+1)^%d divides phi_%d(t).' % (name, hgt, m, hgt))
        idx += 1

# ------------------------------------------------ hostile control family (auxiliary)
R23h = ['r', 'w', 'c', 'alpha'] + ['d%d' % i for i in range(6)]
B.ring('R23h', R23h, {'r': '1'},
       "max's finite-row hostile family (note section 6): a descending pair that fails the "
       'prescribed leading form.  A control, not part of the emptiness chain.')
cs, als = S.symbols('c alpha')
dsy = S.symbols('d0:6')
divisor = r**7 + sum(x * r**i for i, x in enumerate(dsy))
f8 = 8 * S.integrate(divisor, r)
g9 = 9 * S.integrate(r * divisor, r)
B.define('divisor', ex(divisor), 'R23h')
B.define('f8', ex(f8), 'R23h', note='f = 8*int(divisor) dr.')
B.define('g9', ex(g9), 'R23h', note='g = 9*int(r*divisor) dr.')
B.define('df8', ex(S.diff(f8, r)), 'R23h', kind='derivative', of='f8', wrt='r')
B.define('dg9', ex(S.diff(g9, r)), 'R23h', kind='derivative', of='g9', wrt='r')
B.ident('I23.%02d' % idx, 'prescribed_leading_form_row', 'auxiliary', 'poly', 'R23h',
        'r**2*(r-w)**6', 'r**8 - 6*r**7*w + 15*r**6*w**2 - 20*r**5*w**3 + 15*r**4*w**4'
        ' - 6*r**3*w**5 + r**2*w**6',
        'The prescribed leading form H^2 = r^2*(r-lambda_0*w)^6 at lambda_0 = 1; its w^1 row is -6*r^7.')
idx += 1
for N in (0, 1, 2):
    aN = S.Integer(-1)**N / cs**(N + 1)
    SN = w + aN * r**(N + 1) * w**(N + 2)
    FN = f8 + als * SN
    GN = g9 + als * S.Rational(9, 8) * r * SN
    kapH = S.Rational(9, 8) * als**2
    pred = -kapH * (w + (N + 3) * aN * r**(N + 1) * w**(N + 2)
                    + (N + 2) * aN**2 * r**(2 * N + 2) * w**(2 * N + 3))
    lhsj = S.expand(S.diff(FN, r) * S.diff(GN, w) - S.diff(FN, w) * S.diff(GN, r))
    assert S.cancel(S.together(lhsj - pred)) == 0
    sN = 'w + (%s)*r**%d*w**%d' % (S.sstr(aN), N + 1, N + 2)
    fN = 'f8 + alpha*(%s)' % sN
    gN = 'g9 + alpha*(9/8)*r*(%s)' % sN
    dfN = 'df8 + alpha*(%s)' % S.sstr(S.diff(SN, r))
    dgN = 'dg9 + alpha*(9/8)*(%s)' % S.sstr(S.diff(r * SN, r))
    B.ident('I23.%02d' % idx, 'hostile_determinant_N%d' % N, 'auxiliary', 'rat', 'R23h',
            '(%s)*(%s) - (%s)*(%s)' % (dfN, S.sstr(S.diff(GN, w)), S.sstr(S.diff(FN, w)), dgN),
            S.sstr(pred),
            'Hostile family N=%d: J(F_N,G_N) = -kappa*(w + %d*a_N*r^%d*w^%d + %d*a_N^2*r^%d*w^%d) '
            'with kappa = 9*alpha^2/8, a_N = (-1)^%d/c^%d.  The determinant first fails at row %d.'
            % (N, N + 3, N + 1, N + 2, N + 2, 2 * N + 2, 2 * N + 3, N, N + 1, N + 2))
    idx += 1
    geo = w * (cs + r * w) / cs * sum((-r * w / cs)**j for j in range(N + 1))
    B.ident('I23.%02d' % idx, 'hostile_descent_N%d' % N, 'auxiliary', 'rat', 'R23h',
            sN, S.sstr(geo),
            'Hostile family N=%d descends: S_N = w*(c+r*w)/c * sum_{j=0}^{%d} (-r*w/c)^j.' % (N, N))
    idx += 1
    B.define('FNw1_N%d' % N, ex(S.Poly(S.expand(FN), w).nth(1)), 'R23h',
             note='[w^1] of the hostile F at N=%d.' % N)
    B.ident('I23.%02d' % idx, 'hostile_leading_form_failure_N%d' % N, 'auxiliary', 'coeff', 'R23h',
            'FNw1_N%d' % N, '0',
            'Hostile family N=%d: [r^7*w^1]F_N = 0, while the prescribed leading form H^2 '
            'requires -6.  The family therefore never satisfies the m=2 leading-form hypothesis.' % N,
            coeff_var='r', coeff_power=7)
    idx += 1
print('identities now', len(B.data['identities']))

B.renumber('I23.')

# ------------------------------------------------ side conditions
B.side('S23.1', 'exhaustiveness_of_the_parametrization',
       'Every solution of the top data, the degree budget, descent and rows w^5..w^14 equals '
       'F = A^2 + Bq, G = A^3 + (3/2)*A*Bq + (3/8)*Cq + beta*A + alpha*F + gamma for the displayed A, Bq.',
       'It is an induction on the highest nonvanishing row of a difference of two solutions, using '
       'the kernel identities I23.20-I23.23 together with the arithmetic fact that 2j-6e vanishes '
       'only at e=j/3.  The induction and its quantifier over all solutions are not a single '
       'polynomial identity.',
       B.bpre('top_down_kernel'))
B.side('S23.2', 'euler_eigenvalues_never_vanish',
       'For every integer i >= 0: 3i-2 != 0, 3i-1 != 0, and 3i+1 != 0 for i >= 1.',
       'A quantified arithmetic statement over Z, not an identity in a fixed polynomial ring.  '
       'The identities I23.24-I23.41 exhibit the eigenvalue on each monomial; the non-vanishing '
       'is what turns "Euler operator applied to R2 is zero" into "R2 = 0".',
       B.bids('row4_euler', 'row3_euler', 'row1_constant_product'))
B.side('S23.3', 'fixed_system_hypotheses',
       'deg_total F = 8, deg_total G = 12, deg_w F = 6, deg_w G = 9, deg_r F_j <= 8-j, '
       'deg_r G_j <= 12-j, leading forms F^top = r^2*(r-w)^6 and G^top = r^3*(r-w)^9, '
       'and the forced top slice [r^i]F_{4+i} = C(2,i) for i <= 2.',
       'These are the hypotheses of the finite system, imported from the literal-chart corner '
       'theorem and the descent theorem (chart-polygon-consequences.md sections 1-3).  They are '
       'support/degree data about the unknowns, not identities among given polynomials.',
       B.bids('square_root_parametrization'))
B.side('S23.4', 'descent_normalization_at_r_equals_zero',
       'A2(0) = -1 and K(0) = W(0); with W = z constant this gives K(0) = z.',
       'A value of a coefficient function, read off from the forced top slice of descent.  '
       'It enters the forced stratum (I23.15) as a normalization, not as an identity.',
       B.bids('Dcp_equals_z_cubed'))
B.side('S23.5', 'kappa_nonzero',
       'kappa != 0, encoded as eta*kappa - 1 = 0; with I23.15 (kappa = -z^3/8) equivalently z != 0, '
       'encoded as E4 = eta*z - 1 = 0.',
       'An inequation, made algebraic by the Rabinowitsch variable eta.  I23.19 is the resulting '
       'Nullstellensatz identity, so this side condition is fully discharged there.',
       B.bids('nullstellensatz_identity_one'))
B.side('S23.6', 'matrix_rank_statement',
       'The complete 180 x 57 affine system has rank 54 when J(A,Bq)=0 and rank 55 otherwise; the '
       '95 x 57 high-row block has kernel span{F, A, 1}.',
       'A linear-algebra statement over the function field of the 26 F-parameters.  It is an '
       'independent presentation of the same high-row solution, replayed by the reproducer, and '
       'is not used by the contradiction chain I23.01-I23.19.',
       [])

roles = {}
for it in B.data['identities']:
    roles.setdefault(it['role'], []).append(it['id'])
B.dependency(
    'The finite (2,3) chart system with kappa != 0 is empty.  The terminal identity is '
    + B.bid('nullstellensatz_identity_one') + ': '
    'an explicit 1 = sum c_i e_i over the residual coefficient equations E0, E1, E2 and the '
    'Rabinowitsch equation E4 = eta*z - 1.',
    roles.get('load-bearing', []),
    roles.get('auxiliary', []),
    [
        {'step': 1, 'identities': B.bids('square_root_parametrization') + B.bpre('descent_'),
         'what': 'F = A^2 + Bq with A, Bq in the descent ring (descent identities certify (D) for A, Bq, Cq).'},
        {'step': 2, 'identities': B.bids('euclidean_remainder_in_w', 'sigma_row_decomposition'),
         'what': 'Cq is the polynomial part of Bq^2/A, with remainder Sigma of w-degree <= 2.'},
        {'step': 3, 'identities': B.bids('residual_identity', 'determinant_row_decomposition'),
         'what': 'J(F,G) = (3/8)*(J(Bq,Cq) - 2*J(A,Sigma)) and rows w^5..w^14 vanish identically.'},
        {'step': 4, 'identities': B.bids('row4_euler') + B.bpre('euler_3rd_minus2'),
         'what': 'Row 4 is the Euler equation 3*r*R2\' - 2*R2 = 0, hence R2 = 0 (side condition S23.2).'},
        {'step': 5, 'identities': B.bids('row3_euler') + B.bpre('euler_3rd_minus1'),
         'what': 'Row 3 modulo R2 = 0 is 3*r*R1\' - R1 = 0, hence R1 = 0.'},
        {'step': 6, 'identities': B.bids('reduction_modulo_R2_R1', 'row2_first_integral'),
         'what': 'Modulo R2 = R1 = 0 the determinant equals red; row 2 says 6*R0\' - (r*W^3)\' = 0.'},
        {'step': 7, 'identities': B.bids('row1_constant_product') + B.bpre('euler_3rd_plus1'),
         'what': 'Row 1 says (3*r*Dcp\' + Dcp)/8 = -kappa, hence Dcp = -8*kappa is a nonzero constant '
                 'and W = z is a nonzero constant.'},
        {'step': 8, 'identities': B.bids('Dcp_equals_z_cubed', 'forced_U_kills_R2', 'forced_A0_kills_R1'),
         'what': 'Descent pins Dcp = z^3 (so kappa = -z^3/8) and K = z*(1-2*r*L); then R2 = 0 gives U '
                 'and R1 = 0 gives A0.'},
        {'step': 9, 'identities': B.bids('quadratic_T_formula', 'R0_is_the_forced_square', 'row2_final_obstruction'),
         'what': 'R0 = (z^2/4)*T^2 for the quadratic T, and row 2 becomes 3*T*T\' = z.'},
        {'step': 10, 'identities': B.bids('residual_coefficient_equations', 'z_cubed_ideal_certificate', 'nullstellensatz_identity_one'),
         'what': '3*T*T\' = z has no polynomial solution with z != 0: explicit Nullstellensatz identity 1.'},
    ])

B.lean([
    '/-',
    'Lean-syntax sketch for the (2,3) chart-system certificate (T5 extraction).',
    'Every identity below is a polynomial identity over Q in the variables of its ring, so',
    '`ring` (or `linear_combination` with the displayed cofactors) closes it after the',
    'definitions are unfolded.  No calculus is needed: the r-derivative of a coefficient',
    'function is an independent variable (dA0, dA1, ... ) and D is the induced derivation.',
    '-/',
    '',
    '-- ring R23',
    '-- variable (r w A0 A1 A2 W K U dA0 dA1 dA2 dW dK dU : Q)',
    '--',
    '-- The `definitions` array of this JSON gives each name as a FULLY EXPANDED polynomial;',
    '-- in Lean introduce them as `def`s (or `set ... with h`) and unfold with `simp only [...]`',
    '-- before calling `ring`:',
    '--   noncomputable def A  : Q := <definitions["A"].expanded with ** -> ^>',
    '--   noncomputable def Bq : Q := <definitions["Bq"].expanded>',
    '--   ...',
    '-- The derivative definitions Dr_X / Dw_X are the formal derivations applied to X; the',
    '-- verifier recomputes them from `of` and `wrt`, so in Lean they can be either `def`s or',
    '-- the output of a `Derivation` instance.',
    '--',
    '-- Terminal statement (the emptiness conclusion):',
    '--   example (t0 t1 t2 z eta : Q)',
    '--       (E0 : Q := 3*t0*t1 - z) (E1 : Q := 6*t0*t2 + 3*t1^2)',
    '--       (E2 : Q := 9*t1*t2)    (E4 : Q := eta*z - 1) :',
    '--     eta^3*(9*t0^3*t1*E1 - 6*t0^4*E2 - E0*(9*t0^2*t1^2 + 3*t0*t1*z + z^2))',
    '--       - E4*((eta*z)^2 + eta*z + 1) = 1 := by ring',
    '--',
    '-- Per-identity sketches are in the `lean` field of each entry of `identities`.',
])
print(B.dump(OUT))
