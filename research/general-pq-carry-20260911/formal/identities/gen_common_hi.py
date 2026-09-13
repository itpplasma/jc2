"""Pieces shared by the (2,5) and (2,7) identity files."""
import sympy as S
from common import r, w, A0, A1, A2, W, Y, U, dA0, dA1, dA2, dW, dY, dU, ex
import higher as H

RHI = ['r', 'w', 'A0', 'A1', 'A2', 'W', 'Y', 'U',
       'dA0', 'dA1', 'dA2', 'dW', 'dY', 'dU',
       'lambda1', 'lambda3', 'lambda5', 'kappa', 'delta']
RHI_DER = {'r': '1', 'w': '0', 'A0': 'dA0', 'A1': 'dA1', 'A2': 'dA2',
           'W': 'dW', 'Y': 'dY', 'U': 'dU',
           'lambda1': '0', 'lambda3': '0', 'lambda5': '0', 'kappa': '0', 'delta': '0'}


def base_definitions(B, ring='RHI', with_q45=False):
    B.define('Kd', ex(H.Kd), ring,
             note='K = r*Y - A2*W.  Y is polynomial because descent gives A2(0) = -1; this is the '
                  'only place where the descent condition enters the higher-pair chain.')
    B.define('A', ex(H.A), ring)
    B.define('Bq', ex(H.Bq), ring)
    B.define('Cq', ex(H.Cq), ring, note='polynomial part in w of Bq^2/A.')
    B.define('Ep', ex(H.Ep), ring, note='E = R2/r = r*Y^2 + W*(2U + A1*W).')
    B.define('R1', ex(H.R1), ring)
    B.define('R0', ex(H.R0), ring)
    B.define('Sigma', ex(H.Sigma), ring, note='Sigma = Bq^2 - A*Cq = r*Ep*w^2 + R1*w + R0.')
    B.define('Q3', ex(H.Q3), ring, note='polynomial part in w of Bq^3/A.')
    B.define('S3', ex(H.S3), ring, note='S3 = Bq^3 - A*Q3, w-degree <= 2.')
    B.define('F', ex(H.F), ring)
    if with_q45:
        B.define('Q4', ex(H.Q4), ring, note='polynomial part in w of Bq^4/A.')
        B.define('S4', ex(H.S4), ring, note='S4 = Bq^4 - A*Q4, w-degree <= 2.')
        B.define('Q5', ex(H.Q5), ring, note='polynomial part in w of Bq^5/A^3.')
        B.define('S5', ex(H.S5), ring, note='S5 = Bq^5 - A^3*Q5, w-degree <= 8.')


def deriv_definitions(B, names, ring='RHI'):
    table = {'A': H.A, 'Bq': H.Bq, 'Cq': H.Cq, 'Sigma': H.Sigma, 'Q3': H.Q3, 'S3': H.S3,
             'Q4': H.Q4, 'S4': H.S4, 'Q5': H.Q5, 'F': H.F, 'Ep': H.Ep, 'R1': H.R1, 'R0': H.R0}
    for nm in names:
        e = table[nm] if nm in table else H.P[int(nm[1:])]
        B.define('Dr_' + nm, H.D(e), ring, kind='derivative', of=nm, wrt='r')
        B.define('Dw_' + nm, S.diff(S.expand(e), w), ring, kind='derivative', of=nm, wrt='w')


def tail_definitions(B, n, ring='RHI'):
    """Store the cleared Laurent-tail coefficients t_1..t_5 of F^(n/2)."""
    info = []
    for i in range(1, 6):
        num, cst, k = H.cleared(H.TAILS[n][i])
        nm = 'T%d_%d' % (i, n)
        B.define(nm, num, ring,
                 note='t_%d of F^(%d/2) equals %s/(%s*r**%d).' % (i, n, nm, cst, k))
        info.append((nm, cst, k))
    return info


def tail_expr(info, i):
    nm, cst, k = info[i - 1]
    return '(%s)/((%s)*r**%d)' % (nm, cst, k)


def L_expr(info):
    return ' + '.join('(%s)/w**%d' % (tail_expr(info, i), i) for i in range(1, 6))


def tail_bridge(B, n, info, ring='RHI', m=4):
    """Store r^m*w^6*(J(F,P_n)+J(F,L_n)) and its w-degree bound."""
    for i in range(1, 6):
        nm, cst, k = info[i - 1]
        B.define('Dr_' + nm, H.D(B._defs[nm]), ring, kind='derivative', of=nm, wrt='r')
    Ln = sum(H.TAILS[n][i] / w**i for i in range(1, 6))
    val = S.expand(r**m * w**6 * (H.jac(H.F, H.P[n]) + H.jac(H.F, Ln)))
    assert val.is_polynomial(*sorted(val.free_symbols, key=str)), n
    assert S.degree(val, w) <= 5, (n, S.degree(val, w))
    B.define('TailRem%d' % n, val, ring,
             note='r^%d*w^6*(J(F,P%d) + J(F,L%d)) where L%d = sum_(i=1..5) t_i*w^(-i); '
                  'its w-degree is <= 5, i.e. every nonnegative w-row of J(F,P%d)+J(F,L%d) cancels.'
                  % (m, n, n, n, n, n))
    dt = []
    for i in range(1, 6):
        nm, cst, k = info[i - 1]
        dt.append('((Dr_%s)/((%s)*r**%d) - (%d)*(%s)/((%s)*r**%d))' % (nm, cst, k, k, nm, cst, k + 1))
    DL = ' + '.join('(%s)/w**%d' % (dt[i - 1], i) for i in range(1, 6))
    dwL = ' + '.join('(-%d)*(%s)/w**%d' % (i, tail_expr(info, i), i + 1) for i in range(1, 6))
    lhs = ('r**%d*w**6*((Dr_F)*((Dw_P%d) + (%s)) - (Dw_F)*((Dr_P%d) + (%s)))'
           % (m, n, dwL, n, DL))
    return lhs, 'TailRem%d' % n
