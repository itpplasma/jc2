#!/usr/bin/env python3
"""Exact Q computations; universal proofs are in result.md. No external writes."""
import json
from pathlib import Path
import sympy as S

HERE = Path(__file__).resolve().parent
s, y, t, z, U, u, v, X, Y = S.symbols('s y t z U u v X Y')
checks = []


def zero(expr, label):
    if S.cancel(expr) != 0:
        raise AssertionError(f'{label}: {S.factor(expr)}')


def jac(p, q, xx=s, yy=y):
    return S.diff(p, xx)*S.diff(q, yy)-S.diff(p, yy)*S.diff(q, xx)


def order(expr, var=t):
    num, den = S.fraction(S.cancel(expr))
    if num == 0:
        return None  # infinity
    pn, pd = S.Poly(num, var), S.Poly(den, var)
    return min(e[0] for e, _ in pn.terms())-min(e[0] for e, _ in pd.terms())


def record(label, **data):
    checks.append(dict(label=label, status='VERIFIED', **data))


def family(a, M, n, N):
    assert S.gcd(a, M) == 1
    ell = max(0, (n-1+a-1)//a)
    i, j = ell*a-(n-1), 1+ell*M
    b = a+(n-1)*M
    C = S.Integer((-1)**(ell+1)*b)
    B = S.expand((U-1)**ell*(n*j+(n*j+b)*(U-1)))
    D = S.expand(n*M*(U-1)**(ell+1)*U)
    F = S.Integer(1)
    for r in range(1, N+1):
        residual = S.Poly(S.expand(B*F+D*S.diff(F,U)), U).nth(r)
        diagonal = S.Integer((-1)**(ell+1)*(b+n*M*r))
        assert diagonal != 0
        F += -residual/diagonal*U**r
    g = s**n*(1+s**a*y**M)
    h0 = s**i*y**j
    H = h0*F.subs(U, 1+s**a*y**M)/C
    actual = jac(g,H)
    predicted = S.expand((B*F+D*S.diff(F,U))/C)
    zero(actual-predicted.subs(U,1+s**a*y**M), 'source/operator equality')
    assert S.Poly(predicted,U).degree() >= 1
    assert predicted.subs(U,0) == 1
    defect_order = order(predicted-1,U)
    assert defect_order >= N+1
    # Mutation deliberately destroys the prescribed residue identity.
    assert (2*predicted-1).subs(U,0) == 1
    assert -M*i+a*j == b
    record('general_family', a=a, M=M, n=n, N=N, e=b,
           defect_U_order=defect_order, defect_valuation=defect_order*n*M)
    # M=1 gives an independent exact rational chart, not a formal truncation.
    if M == 1:
        chart = {s:1/t, y:t**a*(z*t**n-1)}
        zero(g.subs(chart)-z, 'g chart')
        Hc = S.cancel(H.subs(chart))
        volume = jac(1/t, chart[y], t,z)
        zero(actual.subs(chart)-jac(z,Hc,t,z)/volume, 'volume chain rule')
        assert order(Hc) == b
        assert order(actual.subs(chart)-1) >= (N+1)*n
    return g, H


for args in [(1,1,1,0),(1,1,1,1),(1,1,1,4),(1,1,2,3),
             (2,1,2,3),(3,1,3,2),(1,3,1,3),(2,3,1,3),
             (3,2,2,2),(2,3,3,2),(1,2,3,2)]:
    family(*args)

# Simplest closed formula and all source derivative jets through order two.
g = s+s**2*y
for N in [0,1,3,6]:
    H = -y*sum((1+s*y)**j for j in range(N+1))
    chart = {s:1/t,y:t**2*z-t}
    zero(H.subs(chart)-t*(1-(z*t)**(N+1)), 'geometric chart')
    zero(jac(g,H).subs(chart)-1+(N+2)*(z*t)**(N+1), 'geometric defect')
    # Rational reference mate 1/s has exact Jacobian one.
    for i in range(3):
        for j in range(3-i):
            err = S.diff(H-1/s,s,i,y,j).subs(chart)
            val = order(err)
            # partial_s loses at most zero, partial_y at most two here.
            assert val is None or val >= N+2-2*j
    record('closed_geometric_family', N=N, J_defect_order=N+1)

zero(jac(g,1/s)-1, 'exact rational reference')
assert S.denom(S.cancel(1/s)) == s
assert order((jac(g,y)-1).subs({s:1/t,y:t*t*z-t})) == 0
record('negative_mate_y_and_nonpolynomial_reference')

# Monic controls: independently check the chart and the integral equation.
for r in range(1,7):
    T = sum((-1)**k*S.catalan(k-1)*u**(k-1)*y**k for k in range(1,r+1))
    hh = T+y**(r+1)
    assert S.Poly(hh,y).LC() == 1
    h = hh.subs(u,g)
    hc = hh.subs({u:z,y:t*t*z-t})
    jc = jac(g,h).subs({s:1/t,y:t*t*z-t})
    zero(jc-S.diff(hc,t), 'monic chart differential oracle')
    assert order(hc-t) >= r+1
    assert order(jc-1) >= r
    zero(jac(g,h)-(1+2*s*y)*S.diff(hh,y).subs(u,g), 'retained defect curve')
    # Source equation proving y integral over Q[g,h].
    assert S.Poly(hh-v,y).degree() == r+1
    assert S.Poly(hh-v,y).LC() == 1
    record('monic_full_normalizer_family', r=r, J_defect_order=order(jc-1))

# Freeze the target perturbation identity on independent polynomial inputs.
P = X+Y**2
Q = Y+P**3
for f in [u, v, u+v**2, u**2*v+v+1]:
    for N in [2,4]:
        fp = f.subs({u:P,v:Q}, simultaneous=True)
        Pn = P+P*fp**N
        expected = 1+fp**N+N*P*fp**(N-1)*S.diff(f,u).subs({u:P,v:Q},simultaneous=True)
        zero(jac(Pn,Q,X,Y)-expected, 'perturbation exact determinant')
        assert S.Poly(expected,X,Y).total_degree() > 0
record('target_perturbation_chain_rule', cases=8)

# Genuine unrestricted-degree two-shear automorphisms and four inverse checks.
for m,k in [(2,2),(3,2),(2,5)]:
    P=X+Y**m
    Q=Y+P**k
    gx=u-(v-u**k)**m
    gy=v-u**k
    zero(jac(P,Q,X,Y)-1, 'automorphism determinant')
    zero(gx.subs({u:P,v:Q},simultaneous=True)-X, 'left inverse x')
    zero(gy.subs({u:P,v:Q},simultaneous=True)-Y, 'left inverse y')
    zero(P.subs({X:gx,Y:gy},simultaneous=True)-u, 'right inverse P')
    zero(Q.subs({X:gx,Y:gy},simultaneous=True)-v, 'right inverse Q')
record('automorphisms_no_missing_primes', cases=3)

# The supplied polar-unit control, including its distinct boundary constant.
ss=X-Y**2
G=ss+ss**2*Y
H=Y-X*Y**2+S.Rational(5,2)*Y**4
J=jac(G,H,X,Y)
zero(J-1+3*Y**2*S.diff(G,Y), 'polar unit identity')
chart={X:1/t+(t*t*z-t)**2,Y:t*t*z-t}
Jc=S.cancel(J.subs(chart,simultaneous=True))
assert Jc.subs(t,0) == -2
Jmut=jac(G,H+Y,X,Y)
assert S.cancel(Jmut.subs(chart,simultaneous=True)).subs(t,0) == -3
record('polar_unit_calibration', boundary_J=-2, mutated_boundary_J=-3)

# Three-dimensional dimension check: source determinant and actual chart.
x,y3,z3=S.symbols('x y3 z3')
h=1+x*y3
aa=h**3*z3+y3**2*h*(4+3*x*y3)
bb=y3+3*x*h**2*z3+3*x*y3**2*(4+3*x*y3)
cc=2*x-3*x*x*y3-x**3*z3
zero(S.det(S.Matrix([aa,bb,cc]).jacobian([x,y3,z3]))+2,'C3 determinant')
for point in [(0,0,-S.Rational(1,4)),(1,-S.Rational(3,2),S.Rational(13,2)),
              (-1,S.Rational(3,2),S.Rational(13,2))]:
    subs=dict(zip([x,y3,z3],point))
    assert tuple(S.expand(f).subs(subs) for f in [aa,bb,cc]) == (-S.Rational(1,4),0,0)
T=y3+1/x
zero(cc*T**3-2*T*T+bb*T-2*aa,'C3 cubic')
zero(3*cc*T*T-4*T+bb-2/x,'C3 boundary denominator')
B,C,T=S.symbols('B C T')
D=3*C*T*T-4*T+B
At=(C*T**3-2*T*T+B*T)/2
zero(S.diff(At,T)-D/2,'C3 normalization chart')
assert S.diff(D,B) == 1
record('three_variable_control', source_J=-2, collision_points=3,
       boundary_equation='3*C*T**2-4*T+B', x='2/(3*C*T**2-4*T+B)')

report={'coefficient_field':'Q', 'symbolic_checks':checks,
        'scope':'Exact identities and bounded controls; universal arguments in result.md.',
        'unexpected_failures':[]}
(HERE/'checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':'VERIFIED','records':len(checks),
                  'output':'checks.json','unexpected_failures':[]},indent=2))
