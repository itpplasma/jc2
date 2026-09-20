# Exact local-cluster transport for the canonical quartic.
# This uses the same global anchor and root frame as C21, but does not edit or
# import C21's checker so that its frozen input remains byte-stable.

from sage.all import *
from sage.schemes.curves.zariski_vankampen import braid_in_segment

B = BraidGroup(4)
a, b, c = B.gens()
I = QQbar(sqrt(-1))
rho = QQbar(1) / 25
eps = QQbar(100) / 10**7 + QQbar(37) * I / 10**7

K = PolynomialRing(QQbar, 't')
t = K.gen()
p0 = QQbar(9) / 2 - QQbar(9) * I / 2
t_roots = (t**3 - 3*t - p0).roots(QQbar, multiplicities=False)
t0 = [z for z in t_roots if CC(z).real() < -1 and CC(z).imag() < 0][0]
qbase = t0**4 - 2*t0**2 + eps

S = PolynomialRing(QQbar, names=('x', 'z'))
x, z = S.gens()

def _coeff_segment(PA, QA, PB, QB):
    P = QQbar(PA) + (QQbar(PB) - QQbar(PA))*x
    Q = QQbar(QA) + (QQbar(QB) - QQbar(QA))*x
    f = z**4 - 6*z**2 - 4*P*z + 3*Q
    return B(braid_in_segment((f,), 0, 1))

def _coeff_path(points):
    out = B.one()
    for (PA, QA), (PB, QB) in zip(points[:-1], points[1:]):
        out *= _coeff_segment(PA, QA, PB, QB)
    return out

def _t_segment(ta, tb):
    T = QQbar(ta) + (QQbar(tb) - QQbar(ta))*x
    P = T**3 - 3*T
    Q = T**4 - 2*T**2 + eps
    f = z**4 - 6*z**2 - 4*P*z + 3*Q
    return B(braid_in_segment((f,), 0, 1))

def _t_path(points):
    out = B.one()
    for u, v in zip(points[:-1], points[1:]):
        out *= _t_segment(u, v)
    return out

def _q_loop(P, Qanchor, qr, radius=QQbar(1)/10000):
    bottom = QQbar(qr) - I*radius
    points = [Qanchor, bottom, qr + radius, qr + I*radius,
              qr - radius, bottom, Qanchor]
    out = B.one()
    for qa, qb in zip(points[:-1], points[1:]):
        out *= _coeff_segment(P, qa, P, qb)
    return out

def _local_pair(name, s, delta=QQbar(1)/100):
    s = QQbar(s)
    ps = s**3 - 3*s
    qs = s**4 - 2*s**2
    P = ps + delta
    Qanchor = qs + I/10
    R = PolynomialRing(QQbar, 'q')
    q = R.gen()
    discr = (q**3 - 6*q**2 + (-6*P**2 + 9)*q
             - P**4 + 2*P**2)
    roots = discr.roots(QQbar, multiplicities=False)
    local = [r for r in roots if abs(CC(r - qs)) < 1]
    assert len(local) == 2
    local.sort(key=lambda r: (float(CC(r).real()), float(CC(r).imag())))

    tnear = s - I*rho
    Xnear = (tnear**3 - 3*tnear, tnear**4 - 2*tnear**2 + eps)
    Xlocal = (P, Qanchor)
    connector = (_t_path([t0, tnear])
                 * _coeff_path([Xnear, Xlocal]))
    words = [connector * _q_loop(P, Qanchor, r) * connector.inverse()
             for r in local]
    print(name, 'local q-roots:', local)
    print(name, 'transported meridians:', words)
    print(name, 'commutator:', words[0]*words[1] == words[1]*words[0])
    return words

minus_cusp = _local_pair('cusp -1', -1)
plus_cusp = _local_pair('cusp +1', 1)
node_plus = _local_pair('node +sqrt3', sqrt(3))
node_minus = _local_pair('node -sqrt3', -sqrt(3))

d = c**(-1)*b*c
assert minus_cusp == [a, b]
assert plus_cusp == [d*a*d**(-1), d]
assert node_plus == [c, c**(-1)*a*c]
assert node_minus == [a, a*c*a**(-1)]
assert minus_cusp[0]*minus_cusp[1]*minus_cusp[0] == \
       minus_cusp[1]*minus_cusp[0]*minus_cusp[1]
assert plus_cusp[0]*plus_cusp[1]*plus_cusp[0] == \
       plus_cusp[1]*plus_cusp[0]*plus_cusp[1]
assert node_plus[0]*node_plus[1] == node_plus[1]*node_plus[0]
assert node_minus[0]*node_minus[1] == node_minus[1]*node_minus[0]

print('cusp -1 subgroup = <a,b> (B3 relation passed)')
print('cusp +1 subgroup = <a,c^-1*b*c> (B3 relation passed)')
print('both node subgroups = <a,c> (commutation passed)')
