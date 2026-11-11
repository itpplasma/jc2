# Independent review, scope S3: consistency of the Newton polygons of Proposition 4 with the
# pole orders that the tree builder of the pole-count packet assigns to EVERY boundary curve.
# This is a consistency check of the entry hypothesis, not a derivation of it.
# Run: sage review_tree_consistency.sage
import sys, importlib.util
spec = importlib.util.spec_from_file_location(
    'family', '../../cross-library/orevkov-family-pole-count-20261110/family.py')
family = importlib.util.module_from_spec(spec); spec.loader.exec_module(family)

K.<c> = FunctionField(QQ)
PS.<e> = LaurentSeriesRing(K, default_prec=80)

def rv(xs, ys):
    X = xs^3*ys - xs; z = xs^2*ys
    r = ((z - 1)^2 - ys)*(xs*X - 1)^2
    v = xs/(xs*X - 1)
    return r.valuation(), v.valuation()

def curve(name):
    """generic point of the boundary curve `name` in the frame alpha = (0,1); c is the residue coordinate"""
    if name == 'E0':           return e^-1, c*e^-1
    if name == 'E(-1,0)':      return e^-1, c + 0*e
    if name == 'E(-1,1)':      return e^-1, c*e
    if name == 'Efree2':       return e^-1, c*e^2
    if name == 'T(1,1)':       return e^-1, e^2 + c*e^3
    if name == 'E(0,-1)':      return c + 0*e, e^-1
    if name.startswith('E(1,-'):
        k = int(name[5:-1]);   return e, c*e^-k
    if name.startswith('Z('):
        a, b = [int(s) for s in name[2:-1].split(',')]
        return e^a, e^(-4*a)/(1 + c*e^b)
    raise ValueError(name)

for n in (1, 2, 3):
    R = 2*n + 1
    sol = [s for s in family.solutions(3*R) if s['degP'] == 8*(3*R - 1) and s['degQ'] == 16*R
           and s['m'] == s['d1'] == s['d2'] == s['S1'] == s['k2'] == 1]
    assert len(sol) == 1
    res = family.build(sol[0])
    NP = [(0, 0), (0, 1), (1, 3), (3*n + 1, 0)]       # vertices from Proposition 4 and Lemma 3
    NQ = [(0, 0), (1, 2), (2*n + 1, 0)]
    ok = True; lines = []
    for (name, sq, p, q, rP) in res['graph']:
        or_, ov = rv(*curve(name))
        pp = -min(i*or_ + j*ov for i, j in NP)
        qq = -min(i*or_ + j*ov for i, j in NQ)
        flag = '' if (pp, qq) == (p, q) else '   <-- differs'
        ok = ok and (pp, qq) == (p, q)
        lines.append('   %-9s self-int %3d  ord(r,v)=(%3d,%3d)  builder (p,q)=(%3d,%3d)  polygon (p,q)=(%3d,%3d)%s'
                     % (name, sq, or_, ov, p, q, pp, qq, flag))
    print('R=%d, degrees (%d,%d): %d boundary curves, polygon pole orders equal the builder on all: %s'
          % (R, sol[0]['degP'], sol[0]['degQ'], len(lines), ok))
    if n == 1 or not ok:
        print('\n'.join(lines))

# Branch distribution assumed by rule 3 of the pole-count packet, read off the normal form.
print()
print('branches of the level curves (rule 3: k0 = 3, k1 = 2 on the last toric curve, one branch of Q = c on Z(1,2)):')
P1.<theta> = QQ[]; PS1.<eps> = LaurentSeriesRing(P1.fraction_field(), default_prec=60)
def rvXs(xz, yz):
    Xz = xz^3*yz - xz; zz = xz^2*yz
    return ((zz - 1)^2 - yz)*(xz*Xz - 1)^2, xz/(xz*Xz - 1), Xz, Xz^2 - zz
for n in (1, 2, 3):
    p, q = 3*n + 1, 4*n + 1
    r_, v_, X_, s_ = rvXs(eps^p, eps^(-4*p)/(1 + theta*eps^q))
    ratio = v_[v_.valuation()]/r_[r_.valuation()]^n
    print('  Z(%d,%d): v/r^%d restricts to %s; theta^%d is the coordinate, so the edge forms' % (p, q, n, ratio.factor(), p))
    print('     r^(3n+1) p3(v/r^n) and r^(2n+1) p2(v/r^n) have 3 and 2 zeros on the curve')
r_, v_, X_, s_ = rvXs(eps, eps^-4/(1 + theta*eps^2))
print('  Z(1,2): X = r v^3 + v has order %d with leading coefficient %s, so P = a X + (order >= 0) has no zero;'
      % (X_.valuation(), X_[X_.valuation()]))
print('          s = r v^2 restricts to %s, so Q = b s + const + (order > 0) has one zero' % s_[s_.valuation()])
print('  E: w = 1/v, r = w^4 - w^2, so deg(P|E) = 4 deg A0 = 4(3n+1) and deg(Q|E) = 4 deg B0 = 4(2n+1)')
