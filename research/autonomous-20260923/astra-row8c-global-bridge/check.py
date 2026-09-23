#!/usr/bin/env python3
"""Exact calibration of the original family; no finite search is a proof."""
import json
import sympy as s

x, y, t, B, z, w, lam, c = s.symbols('x y t B z w lam c')
d = s.Rational(1, 4)
A = -16 * B * (B - 1) * (B - d)**2

def zero(expr):
    assert s.cancel(expr) == 0, s.factor(expr)

def leading(expr, variable):
    term = s.cancel(expr).as_leading_term(variable)
    return s.simplify(term)

cases = []
for n in (1, 2, 3):
    beta = x**3 * y**2
    S = x * (1-beta) * (1-4*beta)**2
    T = x**(3*n+3) * y**(2*n+1) * (beta-1)**(3*n+1)
    P = S**2 + lam*T-y
    Q = S**3+s.Rational(3,2)*lam*S*T+S-s.Rational(3,2)*x*y
    # Direct differentiation in the original polynomial coordinates.
    Px, Py, Qx, Qy = (s.diff(P,x), s.diff(P,y), s.diff(Q,x), s.diff(Q,y))
    zero((Px*Qy-Py*Qx).subs(y,0)-1)
    zero((Px*Qy-Py*Qx).subs(x,0)-(1-s.Rational(3,2)*y))
    replacement = {x:B/t**2, y:t**3/B}
    zero(S.subs(replacement, simultaneous=True)-A/t**2)
    b = B**(n+2)*(B-1)**(3*n+1)
    zero(T.subs(replacement, simultaneous=True)-b/t**3)
    # Exact marked leading coefficients, independently substituted.
    Schart = A/t**2
    Tchart = b/t**3
    zero(leading(Schart.subs(B,1+t*z),t)+9*z/t)
    zero(leading(Schart.subs(B,1+t**2*w),t)+9*w)
    assert leading(Tchart.subs(B,1+t*z),t).as_powers_dict()[t] == 3*n-2
    assert leading(Tchart.subs(B,1+t**2*w),t).as_powers_dict()[t] == 6*n-1
    # A rational antiderivative exists by exact polynomial division.
    H = B**n*(B-1)**(3*n)
    assert s.diff(H,B).subs(B,d) == 0
    quotient, remainder = s.div(H-H.subs(B,d), (B-d)**2, B)
    assert remainder == 0
    primitive = -lam/s.Integer(64)*(s.integrate(quotient,B)-H.subs(B,d)/(B-d))
    zero(s.diff(primitive,B)+lam*H/(64*(B-d)**2))
    # Direct weighted Newton substitution t=q^4, B=d+q*z is separate
    # from the valuation inequality proof.
    q = s.symbols('q')
    SS = Schart.subs({t:q**4,B:d+q*z}, simultaneous=True)
    TT = Tchart.subs({t:q**4,B:d+q*z}, simultaneous=True)
    b0 = b.subs(B,d)
    pface = s.expand(s.limit(q**12*(SS**2+lam*TT-q**12/(d+q*z)),q,0))
    qface = s.expand(s.limit(q**18*(SS**3+s.Rational(3,2)*lam*SS*TT+SS-s.Rational(3,2)*q**4),q,0))
    zero(pface-(9*z**4+lam*b0))
    zero(qface-(27*z**6+s.Rational(9,2)*lam*b0*z**2))
    resultant = s.factor(s.resultant(pface,qface,z))
    zero(resultant-s.Rational(3**12,16)*(lam*b0)**6)
    cases.append({'N':n,'b_at_extra_root':str(b0),'resultant':str(resultant)})

# Rational normalization oracle for GI1, independent of the ODE ansatz.
Br = 1/(1-z**2)
vr = z/(1-z**2)
alpha = 4*s.I
ur = alpha*(Br-d)*vr
Fr = alpha*s.Rational(1,2)*(Br-1)*vr
zero(s.diff(Fr,z)-ur/Br*s.diff(Br,z))

# Positive calibration: lambda=0 first-free divisor over the extra root.
Sfree = (A/t**2).subs(B,d+t*z)
zero(s.limit(Sfree,t,0)-3*z**2)

print(json.dumps({'status':'PASS','original_polynomial_cases':cases,
                  'GI1_rational_normalization':'PASS',
                  'lambda_zero_finite_target_divisor':'PASS'},sort_keys=True))
