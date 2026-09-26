#!/usr/bin/env python3
"""w11r1 checks. (1) Hopf-annulus: component linking of a complex curve's boundary
can be negative (two independent paths: Gauss integral; arg-winding of y).
(2) (N) leaf: nonnegative-winding solutions of (T) for F(lambda_S)=+-((1,3)+q(2,-3)),
path A closed form, path B brute force. (3) all small coprime tuples: the core images
retained (1,0),(0,1), caps (-(r1-1)(s1-1),-L), (-L,-(r2-1)(s2-1)) positively span Z^2
iff L>0 (closed form vs brute-force cone test)."""
import math, itertools
from math import gcd
import numpy as np

# ---------- (1) Hopf annulus  Gamma1={y=0}, Gamma2={xy=eps} in the unit 4-ball
eps = 0.3
a2 = (1+math.sqrt(1-4*eps**2))/2; b2 = (1-math.sqrt(1-4*eps**2))/2
a, b = math.sqrt(a2), math.sqrt(b2)
N = 4000
th = np.linspace(0, 2*math.pi, N, endpoint=False)
def to_r4(x, y):
    return np.stack([x.real, x.imag, y.real, y.imag], 1)
K = to_r4(np.exp(1j*th), 0*th+0j)                      # dGamma1, complex orientation
Ja = to_r4(a*np.exp(1j*th), (eps/a)*np.exp(-1j*th))     # outer boundary, ccw in x
Jb = to_r4(b*np.exp(-1j*th), (eps/b)*np.exp(1j*th))     # inner boundary, cw in x
def stereo(P):  # S3 minus (0,0,0,1)... pick pole not on curves: (0,0,-1,0)? use generic pole
    pole = np.array([0.5, 0.5, 0.5, 0.5])
    # rotate pole to e4 via Householder
    e4 = np.array([0, 0, 0, 1.0]); v = pole - e4; H = np.eye(4) - 2*np.outer(v, v)/v.dot(v)
    H = np.diag([-1.0, 1, 1, 1]) @ H   # det +1 rotation, still sends pole to e4
    Q = P @ H.T
    return Q[:, :3]/(1-Q[:, 3:4])
def gauss(A, B):
    A, B = stereo(A), stereo(B)
    dA = np.roll(A, -1, 0)-A; dB = np.roll(B, -1, 0)-B
    mA = A+dA/2; mB = B+dB/2
    s = 0.0
    for i in range(len(mA)):
        r = mA[i]-mB; cr = np.cross(dA[i], dB)
        s += np.sum(np.einsum('ij,ij->i', r, cr)/np.linalg.norm(r, axis=1)**3)
    return s/(4*math.pi)
def wind_y(J):  # path B: lk(J, {y=0}) = degree of arg(y) along J
    y = J[:, 2]+1j*J[:, 3]; d = np.angle(np.roll(y, -1)/y)
    return d.sum()/(2*math.pi)
L0 = to_r4(0*th+0j, np.exp(1j*th))   # calibration: dC of {x=0}; Hopf link of complex lines is +1
M = 800
print(f"(1) calibration lk(dx=0, dy=0): gauss={gauss(L0[::N//800], K[::N//800]):+.3f} winding={wind_y(L0):+.3f}")
sub = slice(None, None, N//M)
for name, J in (("J_a", Ja), ("J_b", Jb)):
    g = gauss(J[sub], K[sub]); w = wind_y(J)
    print(f"(1) lk({name},K): gauss={g:+.3f} winding={w:+.3f}")
print("(1) total lk(dGamma2,dGamma1) = Gamma1.Gamma2 = 0 (xy=eps misses y=0)")

# ---------- (2) (N) leaf: v = sgn*((1,3)+q(2,-3)) = aR1(1,0)+aR2(0,1)+aC1(-2,-9)+aC2(-9,-2)
imgs = [(1, 0), (0, 1), (-2, -9), (-9, -2)]
def closed_form(v):   # path A: take caps only as needed, weight = aC1 (one cap type)
    x, y = v
    t = max(0, math.ceil(-x/-(-2)) if x < 0 else 0, math.ceil(-y/9) if y < 0 else 0)
    # t caps of type (-2,-9) push both coordinates down; need x+2t>=0, y+9t>=0
    t = max(0, math.ceil(max(-x/2, -y/9)))
    return (x+2*t, y+9*t, t, 0)
def brute(v, B=40):   # path B: minimal total weight nonneg solution
    best = None
    for c1 in range(B):
        for c2 in range(B):
            r1 = v[0]+2*c1+9*c2; r2 = v[1]+9*c1+2*c2
            if r1 >= 0 and r2 >= 0:
                s = (r1, r2, c1, c2)
                if best is None or sum(s) < sum(best): best = s
    return best
bad = 0
for sgn in (1, -1):
    for q in range(-6, 7):
        v = (sgn*(1+2*q), sgn*(3-3*q))
        A = closed_form(v); Bs = brute(v)
        okA = all(u >= 0 for u in A) and tuple(sum(A[i]*imgs[i][k] for i in range(4)) for k in (0, 1)) == v
        if not (okA and Bs is not None): bad += 1
        if q in (0, 1) : print(f"(2) sgn={sgn:+d} q={q:+d} v={v} pathA={A} pathB(min weight)={Bs}")
print(f"(2) q in [-6,6], both signs: failures={bad} (0 = every framing admits nonneg windings)")

# ---------- (3) positive spanning for all small coprime tuples
def spans_closed(r1, s1, r2, s2, L, both): return True if both else L > 0
def spans_brute(r1, s1, r2, s2, L, both):
    ims = [(1, 0), (0, 1), (-(r1-1)*(s1-1), -L), (-L, -(r2-1)*(s2-1))]
    if not both: ims[3] = (0, 0)   # no caps over K_2 among the cores in X~
    # positively spanning iff -(1,1) and ... test: every of +-e1,+-e2 in the cone (small coeffs)
    targets = [(-1, 0), (0, -1)]
    for t in targets:   # t reachable iff t - c1*cap1 - c2*cap2 >= 0 for some c1,c2>=0
        ok = any(t[0]-c1*ims[2][0]-c2*ims[3][0] >= 0 and t[1]-c1*ims[2][1]-c2*ims[3][1] >= 0
                 for c1 in range(40) for c2 in range(40))
        if not ok: return False
    return True
tot = mism = 0
for r1, s1, r2, s2 in itertools.product(range(2, 5), range(3, 6), range(2, 5), range(3, 6)):
    if gcd(r1, s1) != 1 or gcd(r2, s2) != 1 or r1 >= s1 or r2 >= s2: continue
    for L in (0, s1*s2):
        for both in (True, False):
            tot += 1; mism += spans_closed(r1, s1, r2, s2, L, both) != spans_brute(r1, s1, r2, s2, L, both)
print(f"(3) cases={tot} mismatches(closed: spans iff both cap types or L>0; vs brute cone test)={mism}")
