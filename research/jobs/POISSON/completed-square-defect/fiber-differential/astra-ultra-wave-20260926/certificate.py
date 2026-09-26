#!/usr/bin/env python3
"""Exact arithmetic certificate; universal normalization proof is in result.md."""
import hashlib
import json
from pathlib import Path
import sympy as S

q, w, s, z, u, k = S.symbols('q w s z u k')
a, b, v, lam, c0, c1, c2, c3, t = S.symbols('a b v lam c0 c1 c2 c3 t')
A = w-v
B = a*w+b
H = lam*w**3*(w-1)
C = c0+c1*w+c2*w**2+c3*w**3
F = H/q**2+(q*A+B)**2+C
P = S.expand(q**2*(F-t))
checks = {}

def zero(name, expression):
    checks[name] = S.cancel(expression) == 0
    assert checks[name], name

def bracket(f, g):
    return S.cancel(q**2*(S.diff(f,q)*S.diff(g,w)-S.diff(f,w)*S.diff(g,q)))

zero('correct_time_denominator', S.diff(P,q)-q**2*S.diff(F,q)-2*P/q)
checks['mutated_q_factor_rejected'] = S.cancel(S.diff(P,q)-q*S.diff(F,q)-2*P/q) != 0
assert checks['mutated_q_factor_rejected']

Q = S.expand(s**8*P.subs({q:1/s,w:z/s**2}))
Q_display = (lam*z**4+c3*z**3+z**2+2*a*z**2*s
    +((a*a+c2)*z*z-lam*z**3-2*v*z)*s*s
    +2*(b-a*v)*z*s**3+((2*a*b+c1)*z+v*v)*s**4
    -2*b*v*s**5+(b*b+c0-t)*s**6)
zero('weighted_compactification', Q-Q_display)
zero('weighted_Pw_derivative', s**6*S.diff(P,w).subs({q:1/s,w:z/s**2})-S.diff(Q,z))
zero('time_form_infinity', (-S.diff(1/s,s))/(s**-6*S.diff(Q,z))-s**4/S.diff(Q,z))
zero('Qz_independent_of_t', S.diff(Q,z,t))
zero('t_enters_at_order_six', S.diff(Q,t)+s**6)

cusp = S.expand(P.subs({q:k*u**3,w:u**2}))
zero('cusp_weight_six', cusp.coeff(u,6)-((b*b+c0-t)*k*k-lam))
zero('cusp_no_weight_seven', cusp.coeff(u,7))
zero('native_endpoint_one', S.diff(P,w).subs({q:0,w:1})-lam)

x, y = S.symbols('x y')
Dx = 1+x*x*y
qx, wx, rx = x*Dx, Dx**2, 2*y+x*x*y*y
zero('decoder_surface_equation', qx*qx*rx-wx*(wx-1))
zero('decoder_bracket_factor_two', S.diff(qx,x)*S.diff(wx,y)-S.diff(qx,y)*S.diff(wx,x)-2*qx*qx)
zero('decoder_inverse_x', qx/Dx-x)
zero('decoder_inverse_y', wx*(Dx-1)/qx**2-y)

# Positive exactness controls, independently explicit rational primitives.
zero('P1_unique_double_pole_can_be_exact', S.diff(1/u,u)+1/u**2)
zero('rational_cusp_can_have_exact_time', S.diff(-2/u,u)-S.diff(u*u,u)/u**3)
zero('simple_rational_native_mate', bracket(w,1/q)-1)
zero('bottom_only_rational_mate', bracket(H/q**2,-q/(lam*w**2))-1)
checks['mutated_time_form_has_nonzero_residue'] = S.residue(-1/q,q,0) == -1
assert checks['mutated_time_form_has_nonzero_residue']

print(json.dumps({'all_passed':all(checks.values()), 'checks':checks}, indent=2))
