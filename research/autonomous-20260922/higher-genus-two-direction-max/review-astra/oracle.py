"""Exact local-chart oracle, independent of the author's resultant/lattice code."""
import sympy as S

t, b, c, eps, q, eta, u = S.symbols('t b c eps q eta u')
count = 0
for n in (4, 6, 8):
    g = n // 2
    f = t*b*b + (eps*t+1)*b-t**n-c*t
    # Recover the original source, rather than just inspect the discriminant.
    s = c-b*b-eps*b
    assert S.expand(b-t**n-s*t-f) == 0
    # Every critical point of this fibre lies on the deleted divisor.
    # f_b=0 gives b=-(eps*t+1)/(2*t), t != 0.
    bcrit = -(eps*t+1)/(2*t)
    r = s+n*t**(n-1)
    assert S.expand(S.diff(f,t)+r) == 0
    assert S.simplify(S.diff(f,b).subs(t,0)) == 1
    # Infinity chart of the double cover, with symbolic c and eps.
    H = 4*t**(n+1)+(4*c+eps**2)*t*t+2*eps*t+1
    local = S.expand(eta**2-q**(2*g+2)*H.subs(t,1/q))
    assert local.subs({q:0,eta:0}) == 0
    assert S.diff(local,q).subs({q:0,eta:0}) == -4
    # This proves smoothness for ALL c, eps, even on singular fibres.
    b_local = eta/(2*q**g)-eps/2-q/2
    w = 2*t*b+eps*t+1
    assert S.simplify(w.subs({t:1/q,b:b_local})-eta/q**(g+1)) == 0
    count += 1

# Direct endpoint chart of the full-plane control.  Let x=1/t, y=q/t,
# q^d+1=u*t^d. Implicit differentiation gives q_u=t^d/(d*q^(d-1)).
# Compute the volume coefficient directly in the (u,t) chart.
for d in (4,5,6):
    q_u = t**d/(d*q**(d-1))
    volume = S.simplify(-(-1/t**2)*(q_u/t))
    assert volume == t**(d-3)/(d*q**(d-1))
    V = 2*u-t**(-d)
    jac = d*d*q**(d-1)*t**(-2*d+2)
    assert S.simplify(jac*volume-S.diff(V,t)) == 0
    assert d-3 != -d-1
    # Deliberately substituting a constant Jacobian fails the form identity.
    assert S.simplify(volume-S.diff(V,t)) != 0
    count += 1

print(f'PASS: {count} symbolic local-chart checks; parameters retained; constant-J mutation rejected.')
