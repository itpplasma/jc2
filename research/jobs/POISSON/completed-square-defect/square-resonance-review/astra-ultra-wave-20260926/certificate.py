#!/usr/bin/env python3
"""Exact algebraic controls for the square-resonance audit; not a root search."""
import hashlib
import json
from pathlib import Path

import sympy as s

q, w, r, v, a, b, lam, x, y = s.symbols("q w r v a b lam x y")
A = w - v
B = a*w + b
H = lam*w**3*(w-1)
F = H/q**2 + q*A*B + q**2*A**2
E = s.expand(q**3*s.diff(F, q))
N = s.expand(q**2*s.diff(F, w))
R = 6*w**2 - (5+4*v)*w + 3*v
C = lam*w**2*R
S0 = 2*a*A*w*(w-1) + B*R
Z = s.expand(a*S0**3 - 8*lam*A*w**2*R**4)
checks = []


def zero(name, expr):
    assert s.cancel(expr) == 0, (name, s.factor(expr))
    checks.append(name)


def nonzero(name, expr):
    assert s.cancel(expr) != 0, name
    checks.append(name)


zero("elimination", A*N-E-C-a*q**3*A**2)
zero("C derivative", C-A*s.diff(H, w)-2*H)
assert s.degree(Z, w) == 11
zero("degree11 leading coefficient", s.Poly(Z, w).LC()+10368*lam)
zero("Z at zero", Z.subs(w, 0)-a*(3*b*v)**3)
zero("R at zero", R.subs(w, 0)-3*v)
zero("R at one", R.subs(w, 1)-(1-v))
zero("R at v", R.subs(w, v)-2*v*(v-1))
zero("S0 modulo R", s.rem(S0-2*a*A*w*(w-1), R, w))
zero("Z at v", Z.subs(w, v)-a*(a*v+b)**3*(2*v*(v-1))**3)
Z_bad = Z.subs(b, -a*v)
zero("bad root exists", Z_bad.subs(w, v))
zero("bad root derivative", s.diff(Z_bad, w).subs(w, v)
     +8*lam*v**2*(2*v*(v-1))**4)

# Reconstruction identities are rational identities, with denominators declared
# nonzero in the proof. The eliminant supplies exactly the cubic relation.
q_star = -S0/(2*A*R)
zero("q cubic residual", q_star**3+C/(a*A**2)+Z/(8*a*A**3*R**3))
q3 = -C/(a*A**2)
E_reduced = -2*H+q3*A*B+2*q_star*q3*A**2
N_reduced = s.diff(H, w)+q3*s.diff(A*B, w)+2*q_star*q3*A
zero("E reconstructed", E_reduced)
zero("N reconstructed", N_reduced)

Q = a**4*(w-1)*(8*w-3)**3-648*lam*w**2*(2*w-1)**4
zero("v1 factorization", Z.subs({v: 1, b: -a})-(w-1)**5*Q)
assert s.degree(Q, w) == 6
zero("Q at zero", Q.subs(w, 0)-27*a**4)
zero("Q at one", Q.subs(w, 1)+648*lam)
zero("Q at half", Q.subs(w, s.Rational(1, 2))+a**4/2)
nonzero("Q at three eighths", Q.subs(w, s.Rational(3, 8)))

# Native polynomial expression, including the boundary critical-point branch.
Fn = lam*r*w**2+q*A*B+q**2*A**2
for branch in [{v: 0}, {b: 0}]:
    for z in [q, w, r]:
        zero("boundary derivative "+str(branch)+" "+str(z),
             s.diff(Fn, z).subs(branch).subs({q: 0, w: 0, r: 0}))

# Positive controls: exact points in three disjoint critical strata.
controls = [
    {v: 2, a: 0, b: 1, lam: -s.Rational(45, 4), q: 1, w: s.Rational(2, 3)},
    {v: 2, a: 1, b: 1, lam: 1, q: 1, w: 1},
    {v: 1, a: -s.Rational(18, 13), b: s.Rational(18, 13),
     lam: s.Rational(1, 26), q: 1, w: 2},
]
for i, point in enumerate(controls):
    zero("critical control E "+str(i), E.subs(point))
    zero("critical control N "+str(i), N.subs(point))
# Negative and deliberately mutated controls reject a noncritical point and
# a sign mutation in the elimination formula.
nonzero("noncritical control", E.subs({v: 2, a: 1, b: 1, lam: 1, q: 1, w: 2}))
nonzero("mutated elimination rejected", A*N-E+C-a*q**3*A**2)

# Reconstruct the decoder's three generator identities by plane differentiation.
D = 1+x**2*y
qd, wd, rd = x*D, D**2, 2*y+x**2*y**2


def jac(u, z):
    return s.diff(u, x)*s.diff(z, y)-s.diff(u, y)*s.diff(z, x)


zero("decoder relation", qd**2*rd-wd*(wd-1))
zero("decoder qw bracket", jac(qd, wd)-2*qd**2)
zero("decoder qr bracket", jac(qd, rd)-2*(2*wd-1))
zero("decoder wr bracket", jac(wd, rd)-4*qd*rd)
nonzero("mutated wr sign rejected", jac(wd, rd)+4*qd*rd)
for point in [{x: 1, y: 0}, {x: -1, y: -2}]:
    assert tuple(z.subs(point) for z in [qd, wd, rd]) == (1, 1, 0)

# A named finite calibration of the formal coefficient formula only. The
# arbitrary-degree statement is established separately in result.md.
z, k = s.symbols("z k")
for i in [1, 3, 5, 7, 9]:
    direct = s.series((1+k/A**2*z+H/A**2*z**4)**s.Rational(i, 2), z, 0, i+1).removeO()
    expected = 0
    for h in range(i//4+1):
        j = i-4*h
        expected += (s.binomial(s.Rational(i, 2), j+h)*s.binomial(j+h, h)
                     *k**j*H**h*A**(-i+6*h))
    zero("formal coefficient calibration "+str(i), A**i*direct.coeff(z, i)-expected)
    zero("leading pole calibration "+str(i),
         s.cancel(A**i*expected).subs(w, v)-s.binomial(s.Rational(i, 2), i)*k**i)

print(json.dumps({"status": "PASS", "identity_and_control_checks": len(checks),
                  "positive_critical_controls": len(controls),
                  "symbolic_degree_Z": s.degree(Z, w),
                  "symbolic_degree_Q": s.degree(Q, w),
                  "sympy_version": s.__version__,
                  "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  "scope": "exact algebra and controls; uniform proof is in result.md"},
                 indent=2, default=int))
