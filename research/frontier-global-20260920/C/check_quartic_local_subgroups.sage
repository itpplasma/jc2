# Exact local-cluster transport for the canonical quartic.
# This uses the same global anchor and root frame as C21, but does not edit or
# import C21's checker so that its frozen input remains byte-stable.

from sage.all import *
from sage.schemes.curves.zariski_vankampen import braid_in_segment

Br = BraidGroup(4)
A, B, C = Br.gens()
I = QQbar(sqrt(-1))
rho = QQbar(1) / 25
eps = QQbar(100) / 10**7 + QQbar(37) * I / 10**7

# The same independent radial nonvanishing bound used for C21 certifies the
# approach sections q(t)+lambda*eps on every t-connector below.
CIF = ComplexIntervalField(212)
RIF = RealIntervalField(212)
eps_bound = CIF(eps).abs()
radial_cache = {}

def _radial_segment(ta, tb):
    key = (str(ta), str(tb))
    if key in radial_cache:
        return
    for depth in range(0, 15):
        n = 2**depth
        certified = True
        for j in range(n):
            u = CIF(RIF(QQ(j)/n, QQ(j + 1)/n))
            T = CIF(ta) + (CIF(tb) - CIF(ta))*u
            dcoef = T**4 - 2*T**2 - 2
            ccoef = 3*(T - 1)**3*(T + 1)**3*(T**2 - 3)
            lhs = ccoef.abs().lower()
            # Keep all arithmetic interval-valued until the final endpoint.
            rhs = (eps_bound**2 + 3*eps_bound*dcoef.abs()).upper()
            if not lhs > rhs:
                certified = False
                break
        if certified:
            radial_cache[key] = depth
            return
    raise AssertionError('radial bound failed on %s -> %s' % (ta, tb))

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
    return Br(braid_in_segment((f,), 0, 1))

def _coeff_path(points):
    out = Br.one()
    for (PA, QA), (PB, QB) in zip(points[:-1], points[1:]):
        out *= _coeff_segment(PA, QA, PB, QB)
    return out

def _t_segment(ta, tb):
    _radial_segment(ta, tb)
    T = QQbar(ta) + (QQbar(tb) - QQbar(ta))*x
    P = T**3 - 3*T
    Q = T**4 - 2*T**2 + eps
    f = z**4 - 6*z**2 - 4*P*z + 3*Q
    return Br(braid_in_segment((f,), 0, 1))

def _t_path(points):
    out = Br.one()
    for u, v in zip(points[:-1], points[1:]):
        out *= _t_segment(u, v)
    return out

def _q_loop(P, Qanchor, qr, radius=QQbar(1)/10000):
    bottom = QQbar(qr) - I*radius
    points = [Qanchor, bottom, qr + radius, qr + I*radius,
              qr - radius, bottom, Qanchor]
    out = Br.one()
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
    local_radius = RIF(QQ(1) / 10000)
    assert CIF(local[0] - local[1]).abs().lower() > (2*local_radius).upper()
    assert all(CIF(Qanchor - r).abs().lower() > local_radius
               .upper() for r in local)
    assert min(CIF(r - qs).abs().lower()
               for r in roots if r not in local) > RIF(1).upper()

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

d = C**(-1)*B*C
assert minus_cusp == [A, B]
assert plus_cusp == [d*A*d**(-1), d]
assert node_plus == [C, C**(-1)*A*C]
assert node_minus == [A, A*C*A**(-1)]
assert minus_cusp[0]*minus_cusp[1]*minus_cusp[0] == \
       minus_cusp[1]*minus_cusp[0]*minus_cusp[1]
assert plus_cusp[0]*plus_cusp[1]*plus_cusp[0] == \
       plus_cusp[1]*plus_cusp[0]*plus_cusp[1]
assert node_plus[0]*node_plus[1] == node_plus[1]*node_plus[0]
assert node_minus[0]*node_minus[1] == node_minus[1]*node_minus[0]

print('cusp -1 subgroup = <A,B> (B3 relation passed)')
print('cusp +1 subgroup = <A,C^-1*B*C> (B3 relation passed)')
print('both node subgroups = <A,C> (commutation passed)')
print('radial approach bounds passed on %d t-segments' % len(radial_cache))
