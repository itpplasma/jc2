# Exact transport check for the normal push-off of the canonical quartic.
# Run with Sage 10.9 (or a later Sage exposing braid_in_segment).
# This is a finite path certificate, not a replacement for the topological
# statement that the chosen q-offset is the intended normal-circle framing.

from sage.all import *
from sage.schemes.curves.zariski_vankampen import braid_in_segment

Br = BraidGroup(4)
A, B, C = Br.gens()
I = QQbar(sqrt(-1))
rho = QQbar(1) / 25
eps = QQbar(100) / 10**7 + QQbar(37) * I / 10**7

# Independent radial nonvanishing oracle.  For every t-segment below it
# proves, by complex interval subdivision, the reverse-triangle bound
# |3(t-1)^3(t+1)^3(t^2-3)| > |eps|^2 + 3|eps||t^4-2t^2-2|.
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

# This is the negative-real/negative-imaginary root over the C/14 basepoint.
K = PolynomialRing(QQbar, 't')
t = K.gen()
p0 = QQbar(9) / 2 - QQbar(9) * I / 2
t_roots = (t**3 - 3*t - p0).roots(QQbar, multiplicities=False)
t0 = [z for z in t_roots if CC(z).real() < -1 and CC(z).imag() < 0][0]

S = PolynomialRing(QQbar, names=('x', 'z'))
x, z = S.gens()

def _segment(ta, tb, qshift=eps):
    """Continue the four roots along one affine parameter segment."""
    assert qshift == eps
    _radial_segment(ta, tb)
    T = QQbar(ta) + (QQbar(tb) - QQbar(ta))*x
    p = T**3 - 3*T
    q = T**4 - 2*T**2 + qshift
    f = z**4 - 6*z**2 - 4*p*z + 3*q
    return Br(braid_in_segment((f,), 0, 1))

def _path(points):
    out = Br.one()
    for u, v in zip(points[:-1], points[1:]):
        out *= _segment(u, v)
    return out

def _small_loop(s):
    # bottom -> right -> top -> left -> bottom is positive orientation.
    s = QQbar(s)
    bottom = s - I*rho
    return _path([t0, bottom, s + rho, s + I*rho,
                  s - rho, bottom, t0])

w_cusp_plus = _small_loop(1)
w_cusp_minus = _small_loop(-1)
w_node_plus = _small_loop(sqrt(3))
w_node_minus = _small_loop(-sqrt(3))

# A positive large square in the affine t-plane.  Its inverse is the
# positively oriented peripheral loop about t=infinity on P^1.
R = QQbar(4)
w_large = _path([t0, R - I*R, R + I*R, -R + I*R,
                  -R - I*R, R - I*R, t0])

def _normal_segment(qa, qb):
    p = p0
    q = QQbar(qa) + (QQbar(qb) - QQbar(qa))*x
    f = z**4 - 6*z**2 - 4*p*z + 3*q
    return Br(braid_in_segment((f,), 0, 1))

qbase = t0**4 - 2*t0**2
_radial_segment(t0, t0)
normal_points = [qbase + eps, qbase + I*eps,
                 qbase - eps, qbase - I*eps, qbase + eps]
w_normal = Br.one()
for u, v in zip(normal_points[:-1], normal_points[1:]):
    w_normal *= _normal_segment(u, v)

# Source-to-root adapter check.  At the same regular p-fibre and the same
# anchor q=q(t0)+eps used by the peripheral transport, three based meridians
# of the q-roots map to a generating triple in B4.
Q = PolynomialRing(QQbar, 'q')
q = Q.gen()
q_discriminant = (q**3 - 6*q**2 + (-6*p0**2 + 9)*q
                  - p0**4 + 2*p0**2)
q_roots = q_discriminant.roots(QQbar, multiplicities=False)
q_roots.sort(key=lambda z: (float(CC(z).real()), float(CC(z).imag())))

def _q_segment(qa, qb):
    Qx = QQbar(qa) + (QQbar(qb) - QQbar(qa))*x
    f = z**4 - 6*z**2 - 4*p0*z + 3*Qx
    return Br(braid_in_segment((f,), 0, 1))

def _fiber_meridian(qr):
    small = QQbar(1) / 10**6
    bottom = QQbar(qr) - I*small
    points = [qbase + eps, bottom, qr + small,
              qr + I*small, qr - small, bottom, qbase + eps]
    out = Br.one()
    for u0, v0 in zip(points[:-1], points[1:]):
        out *= _q_segment(u0, v0)
    return out

fiber_images = [_fiber_meridian(qr) for qr in q_roots]
assert fiber_images == [A, B, B*C*B**(-1)]
assert B**(-1)*fiber_images[2]*B == C

U = B*A**2*B
expected = {
    'cusp+': A**(-1)*C**(-1)*U*C,
    'cusp-': U*A**(-1),
    'node+': A*C*A**(-1),
    'node-': A*C*A**(-1),
    'normal': A,
}
actual = {
    'cusp+': w_cusp_plus,
    'cusp-': w_cusp_minus,
    'node+': w_node_plus,
    'node-': w_node_minus,
    'normal': w_normal,
}

for name in actual:
    print('%s: %s' % (name, actual[name]))
    assert actual[name] == expected[name]
    assert actual[name]*A == A*actual[name]

print('large-positive:', w_large)
print('infinity-positive:', w_large**(-1))
print('q-fibre meridians ->', fiber_images)
print('q-fibre image contains standard A,B,C')
print('normal and four finite loops: exact transport checks passed')
print('radial homotopy bounds passed on %d t-segments' % len(radial_cache))

# This is the image generated by the normal meridian and the four finite
# normalization loops.  No centralizer theorem is used in this equality.
print('Gamma = <A,C,U>, U=B*A^2*B (by exact B4 equalities)')
