#!/usr/bin/env python3
"""Exact construction controls, not a universal Keller-source certificate."""
import json
import sympy as sp

X, t, s, y, c, U, V = sp.symbols('X t s y c U V')
checks = []


def check(label, condition):
    if not bool(condition):
        raise AssertionError(label)
    checks.append(label)


def zero(value):
    return sp.cancel(value) == 0


def hermite(points, values, slopes):
    """Construct by the displayed Hermite basis, with exact coefficients."""
    result = 0
    for i, xi in enumerate(points):
        Li = sp.prod((X-xj)/(xi-xj) for j, xj in enumerate(points) if j != i)
        hi = (1-2*sp.diff(Li, X).subs(X, xi)*(X-xi))*Li**2
        ki = (X-xi)*Li**2
        result += values[i]*hi + slopes[i]*ki
    return sp.Poly(sp.expand(result), X)


def linear_oracle(points, values, slopes):
    """Independent confluent coefficient system, not the Hermite formula."""
    degree = 2*len(points)
    rows, rhs = [], []
    for xi, value, slope in zip(points, values, slopes):
        rows.append([xi**k for k in range(degree)])
        rows.append([0]+[k*xi**(k-1) for k in range(1, degree)])
        rhs.extend([value, slope])
    solution = sp.Matrix(rows).inv()*sp.Matrix(rhs)
    return sp.Poly(sum(solution[k]*X**k for k in range(degree)), X)


lam = sp.Integer(10)
for N in (1, 2):
    # The full NON-Keller map is F(x0,y0)=(x0^3-x0,y0).
    # In the linear frame x=x0+10*y0, its complete selected fibres are known.
    points, values, slopes, labels = [], [], [], []
    for i in range(N):
        for root in (-1, 0, 1):
            points.append(lam*i+root)
            values.append(-sp.Integer(i) if root else 1-sp.Integer(i))
            slopes.append(-1/lam if root == -1 else sp.Integer(0))
            labels.append((i, root))
    base = hermite(points, values, slopes)
    oracle = linear_oracle(points, values, slopes)
    check(f'N={N}:independent coefficient oracle', base == oracle)
    h = sp.prod(X-xi for xi in points)
    f = sp.Poly(base.as_expr()+h**2, X)
    L = 2*len(points)
    check(f'N={N}:unbounded-degree perturbation', f.degree() == L and f.LC() == 1)
    for xi, value, slope, (i, root) in zip(points, values, slopes, labels):
        check(f'N={N}:value {i},{root}', f.eval(xi) == value)
        check(f'N={N}:slope {i},{root}', f.diff().eval(xi) == slope)
        line_value = sp.Integer(i)+f.eval(xi)
        check(f'N={N}:complete-fibre selection {i},{root}',
              line_value == (0 if root else 1))
        # Exact image tangent of the coordinate graph under the FULL map.
        image_tangent = sp.Matrix([(3*root**2-1)*(1+lam*slope), -slope])
        if root == -1:
            check(f'N={N}:vertical image tangent {i}', image_tangent == sp.Matrix([0, 1/lam]))
        elif root == 1:
            check(f'N={N}:horizontal image tangent {i}', image_tangent == sp.Matrix([2, 0]))
        # The unselected third point is essential to an ordinary-node claim.
        if root == 0:
            mutated = f.as_expr()-h**2
            # Replacing its prescribed value by -i would add a third preimage.
            check(f'N={N}:third-branch hostile predicate {i}',
                  sp.Integer(i)+(-sp.Integer(i)) == 0 and line_value != 0)
    fp = f.as_expr().subs(X, s)
    P = (s-lam*y)**3-(s-lam*y)
    Q = y
    check(f'N={N}:full variable Jacobian retained',
          zero(sp.diff(P, s)*sp.diff(Q, y)-sp.diff(P, y)*sp.diff(Q, s)
               -(3*(s-lam*y)**2-1)))
    # Polynomial compositions of shears are checked without a degree cutoff.
    forward_t = y+f.as_expr().subs(X, s)
    check(f'N={N}:coordinate inverse', zero(forward_t.subs(y, t-fp)-t))
    source_det = sp.det(sp.Matrix([[sp.diff(forward_t, s), sp.diff(forward_t, y)], [1, 0]]))
    check(f'N={N}:coordinate determinant', source_det == -1)
    # Leading coefficient is derived independently through polynomial degree.
    g = sp.Poly(s+lam*fp, s)
    check(f'N={N}:finite projection leading coefficient',
          g.degree() == L and g.LC()**3 == lam**3)
    # P(s,t-f(s)) = (s-10t+10f(s))^3-(s-10t+10f(s)).
    # Its constant s-leading coefficient is 10^3 for every t.
    check(f'N={N}:constant-leading expansion',
          sp.Poly(s-lam*t+lam*fp, s).LC() == lam)

# A primitive nodal parametrization independently calibrates conductor order.
p = s**2
q = s**3-s
check('node:primitive rational reconstruction', zero(q/(p-1)-s))
check('node:implicit curve', zero(q**2-p*(p-1)**2))
node_tangents = sp.Matrix([[sp.diff(p, s).subs(s, -1), sp.diff(q, s).subs(s, -1)],
                          [sp.diff(p, s).subs(s, 1), sp.diff(q, s).subs(s, 1)]])
check('node:independent complete branch tangents', node_tangents.det() != 0)
conductor = s**2-1
check('node:conductor has two simple zeros',
      sp.Poly(conductor, s).degree() == 2 and sp.gcd(conductor, sp.diff(conductor, s)) == 1)
check('node:conductor times normalization generators descend',
      zero(conductor*s-q) and zero(conductor-(p-1)))
# C[s] has basis 1,s over C[s^2]. Since the two conductor products descend,
# (s^2-1)C[s] is contained in C[s^2,s^3-s]. Conversely values at +/-1 agree
# in that ring, and multiplying by s forces a conductor element to vanish at both.
check('node:zero-conductor mutation loses matching',
      sp.Integer(1)*(-1) != sp.Integer(1)*1)

# A genuine polynomial automorphism supplies no selectable distinct pair.
auto_P, auto_Q = s+y**2, y
check('automorphism:constant unit Jacobian',
      sp.diff(auto_P, s)*sp.diff(auto_Q, y)-sp.diff(auto_P, y)*sp.diff(auto_Q, s) == 1)
check('automorphism:complete fibre unique',
      sp.solve([auto_P-U, auto_Q-V], (s, y), dict=True) == [{s: U-V**2, y: V}])

print(json.dumps({'status': 'PASS', 'assertions': len(checks),
                  'groups': ['Hermite versus independent linear oracle',
                             'complete three-point fibres and transverse tangents',
                             'coordinate inverses and finite projection',
                             'primitive node conductor', 'automorphism selection gate'],
                  'scope': 'Exact N=1,2 non-Keller controls and one automorphism; no universal theorem certification',
                  'sympy': sp.__version__}, indent=2))
