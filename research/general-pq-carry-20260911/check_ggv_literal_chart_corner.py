#!/usr/bin/env python3
"""Exact behavioral checks for the GGV literal-chart audit.

No repository imports, mutations, external model calls, or network access.
The universal proof is in candidate.md. These tests check algebraic consequences
and hostile examples against predictions written there before this run.
"""
from functools import cmp_to_key
from math import gcd
import sympy as s

x, y = s.symbols('x y')
checks = 0


def require(condition, label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1


def equal(a, b, label):
    require(s.cancel(s.expand(a-b)) == 0, label)


def bracket(a, b):
    return s.diff(a, x)*s.diff(b, y)-s.diff(a, y)*s.diff(b, x)


def support(a):
    return set(s.Poly(a, x, y).monoms())


def cross(o, a, b):
    return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])


def hull(a):
    pts = sorted(support(a))
    lo, hi = [], []
    for point in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], point) <= 0:
            lo.pop()
        lo.append(point)
    for point in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], point) <= 0:
            hi.pop()
        hi.append(point)
    return lo[:-1]+hi[:-1]


def primitive(a, b):
    g = gcd(abs(a), abs(b))
    return (a//g, b//g)


def directions(a):
    h = hull(a)
    return {primitive(v[1]-u[1], u[0]-v[0])
            for u, v in zip(h, h[1:]+h[:1])}


def angle_cmp(a, b):
    half = lambda v: 0 if (v[1] > 0 or (v[1] == 0 and v[0] > 0)) else 1
    if half(a) != half(b):
        return -1 if half(a) < half(b) else 1
    det = a[0]*b[1]-a[1]*b[0]
    return -1 if det > 0 else (1 if det < 0 else 0)


def successor(a):
    ds = sorted(directions(a)-{(1, 0)}, key=cmp_to_key(angle_cmp))
    return ds[0]


def face(a, weight):
    poly = s.Poly(a, x, y)
    r, t = weight
    degree = max(r*i+t*j for (i, j), c in poly.terms())
    terms = [((i, j), c) for (i, j), c in poly.terms() if r*i+t*j == degree]
    result = sum(c*x**i*y**j for (i, j), c in terms)
    pts = sorted([v for v, c in terms], key=lambda v: -t*v[0]+r*v[1])
    return degree, result, pts[0], pts[-1]


def xleading(a, p):
    return s.Poly(a, x).coeff_monomial(x**p)


def order_at(a, root):
    if s.expand(a) == 0:
        return s.oo
    z = s.Dummy('z')
    return min(s.Poly(s.expand(a.subs(y, z+root)), z).monoms())[0]


def axis_degree(a):
    return s.degree(s.expand(a.subs(y, 0)), x)


def polygon_check(name, a, vertices, succ):
    require(set(hull(a)) == set(vertices), name+' vertices')
    require(successor(a) == succ, name+' successor')
    # Independent exposed-face oracle: every computed edge has a supporting
    # weight with at least two support points; endpoints are its hull vertices.
    for r, t in directions(a):
        degree, leading, st, en = face(a, (r, t))
        require(st != en and st in vertices and en in vertices, name+' supporting face')
        require(all(r*i+t*j <= degree for i, j in support(a)), name+' halfplane')
    print(name, 'vertices=', sorted(vertices), 'Dir=', sorted(directions(a)), 'Succ=', succ)


def chart_check(name, a, p, unique_strip=True, axis_bound=True):
    pts = support(a)
    require(all(0 <= i <= p and 0 <= j <= 3*p for i, j in pts), name+' rectangle')
    equal(face(a, (1, 1))[1], x**p*y**(3*p), name+' total top')
    equal(s.Poly(a, y).coeff_monomial(y**(3*p)), x**p, name+' leading y')
    equal(s.Poly(a, y).coeff_monomial(y**(3*p-1)), 0, name+' depression')
    require(all(j-i <= 2*p for i, j in pts), name+' weak strip')
    if unique_strip:
        require({(i, j) for i, j in pts if j-i == 2*p} == {(p, 3*p)}, name+' strict strip endpoint')
        candidates = [s.Rational(3*p-j, p-i) for i, j in pts if i < p]
        t = min(candidates)
        require(t > 1, name+' upper slope >1')
        require(successor(a) == primitive(-int(t.p), int(t.q)), name+' slope formula')
    if axis_bound:
        require(axis_degree(a) <= p-2, name+' stated axis bound')


def roots_partition(poly):
    return sorted(int(e) for factor, e in s.factor_list(poly, y)[1])


print('SymPy', s.__version__)
p, q = 8, 12
require(gcd(p, q) == 4 and p % 4 == q % 4 == 0 and q % p != 0, 'degree dictionary')
require(gcd(4*p, 4*q) == 16, 'ordinary degree gcd')

# C1: weak strip does not imply its unique endpoint.
P0 = x**p*y**(3*p)+x**(p-2)*y**(3*p-2)+y+1
Q0 = x**q*y**(3*q)+x**(q-2)*y**(3*q-2)+x+y+1
polygon_check('C1-P', P0, [(0, 0), (p, 3*p), (p-2, 3*p-2), (0, 1)], (-1, 1))
polygon_check('C1-Q', Q0, [(0, 0), (1, 0), (q, 3*q), (q-2, 3*q-2), (0, 1)], (-1, 1))
chart_check('C1-P', P0, p, unique_strip=False)
chart_check('C1-Q', Q0, q, unique_strip=False)
require(len(support(face(P0, (-1, 1))[1])) == 2, 'C1 bad endpoint visible')

# C2: squarefree C^p, all support conditions, but not Keller or standardizable.
C = y**3-y
R = x*C-y
P = s.expand(R**p+1)
Q = s.expand(R**q+x+1)
polygon_check('C2-P', P, [(0, 0), (p, p), (p, 3*p), (0, p)], (-2, 1))
polygon_check('C2-Q', Q, [(0, 0), (1, 0), (q, q), (q, 3*q), (0, q)], (-2, 1))
chart_check('C2-P', P, p)
chart_check('C2-Q', Q, q)
equal(xleading(P, p), C**p, 'C2 A_p')
equal(xleading(Q, q), C**q, 'C2 B_q')
equal(bracket(P, Q), -p*R**(p-1)*s.diff(R, y), 'C2 non-Keller determinant')
require(s.Poly(bracket(P, Q), x, y).total_degree() > 0, 'C2 determinant nonconstant')
require(face(P, (1, 0))[2:] == ((p, p), (p, 3*p)), 'C2 right endpoints')
for root in (-1, 0, 1):
    require(order_at(C**p, root) == p, 'C2 translated st on diagonal')
require(order_at(C**p, 2) == 0, 'C2 nonroot translation')

# Triple and double-plus-simple C^p controls.
Rt = x*y**3-y
Pt = s.expand(Rt**p+1)
polygon_check('triple-P', Pt, [(0, 0), (p, 3*p), (0, p)], (-2, 1))
chart_check('triple-P', Pt, p)
require(face(Pt, (1, 0))[2:] == ((p, 3*p), (p, 3*p)), 'triple endpoints')
Cd = (y-1)**2*(y+2)
Pd = s.expand((x*Cd-y)**p+1)
polygon_check('double-P', Pd, [(0, 0), (p, 0), (p, 3*p), (0, p)], (-2, 1))
chart_check('double-P', Pd, p, axis_bound=False)
require(axis_degree(Pd) == p, 'double artificial C^p violates axis premise')
Pd_shift = s.expand(Pd.subs(y, y+1))
polygon_check('double-P-shift', Pd_shift, [(0, 0), (p, 2*p), (p, 3*p), (0, p)], (-2, 1))
equal(xleading(Pd_shift, p), y**(2*p)*(y+3)**p, 'double root translation')
require(face(Pd_shift, (1, 0))[2] == (p, 2*p), 'double standard after translation')
require(order_at(Cd**p, -2) == p, 'simple root cannot standardize double control')

# General cubic affine covariance and exact GGV endnote-14 composition.
e1, e2, e3, u, v, r, c, lam = s.symbols('e1 e2 e3 u v r c lam')
Cg = (y-e1)*(y-e2)*(y-e3)
equal(Cg.subs(y, v*y+c), v**3*s.prod(y-(e-c)/v for e in (e1, e2, e3)), 'general cubic affine roots')
equal(s.diff(Cg, y).subs(y, e1), (e1-e2)*(e1-e3), 'general cubic simple-root certificate')
equal(s.discriminant(Cg, y), (e1-e2)**2*(e1-e3)**2*(e2-e3)**2, 'general cubic discriminant')
# Degree-three complete sample, with independent arbitrary lower coefficients.
a0, a1, a2 = s.symbols('a0 a1 a2')
Psmall = x**3*Cg+x**2*a2+x*a1+a0
aff = Psmall.subs({x:u*x+r, y:v*y+c}, simultaneous=True)
equal(xleading(aff, 3), u**3*Cg.subs(y, v*y+c), 'highest-x affine covariance with all lower rows')
def flip(f):
    return f.subs({x:y, y:-x}, simultaneous=True)
def tau(f):
    return f.subs(y, y+lam)
equal(flip(tau(flip(x))), -x+lam, 'GGV endnote 14 x image')
equal(flip(tau(flip(y))), -y, 'GGV endnote 14 y image')
endnoteP = Psmall.subs({x:-x+lam, y:-y}, simultaneous=True)
equal(xleading(endnoteP, 3), (-1)**3*Cg.subs(y, -y), 'endnote leading coefficient')
# Explicit negative Laurent terms stay negative under y-translation.
t = s.symbols('t')
for k in (1, 2, 3, 4):
    jet = s.series((y+c)**(-k), y, s.oo, 6).removeO()
    require(all(term.as_powers_dict().get(y, 0) < 0 for term in s.Add.make_args(s.expand(jet))), 'negative Laurent tail translation')

# All thirteen actual leading strata. Data copied explicitly from the table,
# not recovered from candidate.md or from a repository checker.
rows = [
 ('H2a',2,(0,2,10),(-4,5,-1)),
 ('H2b',2,(2,2,8),(-1,1,0)),
 ('H2c',2,(0,6,6),(0,1,-1)),
 ('H4a',4,(0,1,11),(-10,11,-1)),
 ('H4b',4,(0,3,9),(-2,3,-1)),
 ('H4c',4,(0,5,7),(-2,7,-5)),
 ('H4d',4,(1,1,10),(-1,1,0)),
 ('H4e',4,(1,2,9),(-7,8,-1)),
 ('H4f',4,(1,3,8),(-5,7,-2)),
 ('H4g',4,(1,5,6),(-1,5,-4)),
 ('H4h',4,(2,3,7),(-4,5,-1)),
 ('H4i',4,(2,5,5),(0,1,-1)),
 ('H4j',4,(3,3,6),(-1,1,0)),
]
for name, h, ks, roots in rows:
    weights = [s.Rational(k, 4) for k in ks]
    A = s.prod((y-root)**(p*k//4) for root, k in zip(roots, ks))
    B = s.prod((y-root)**(q*k//4) for root, k in zip(roots, ks))
    Cactual = y**3-s.Rational(1,2)*sum(w*root**2 for w,root in zip(weights,roots))*y-s.Rational(1,3)*sum(w*root**3 for w,root in zip(weights,roots))
    require(sum(roots) == 0 and sum(w*root for w,root in zip(weights,roots)) == 0, name+' depression')
    require(s.discriminant(Cactual,y) != 0, name+' squarefree C')
    require(s.degree(A,y) == 3*p and s.degree(B,y) == 3*q, name+' leading degrees')
    require(s.expand(A-Cactual**p) != 0, name+' A differs from C^p')
    # Local expansion in t=1/y is an independent computation of the positive part.
    normalized = s.prod((1-root*t)**(p*k//4) for root,k in zip(roots,ks))
    unitjet = s.series(normalized,t,0,4).removeO()
    rootjet = s.series(unitjet**s.Rational(1,p),t,0,4).removeO()
    equal(s.expand(y**3*rootjet.subs(t,1/y)), Cactual, name+' actual positive part')
    choice = next(i for i,k in enumerate(ks) if k>4)
    chosenroot = roots[choice]
    Ast = s.expand(A.subs(y,y+chosenroot))
    Bst = s.expand(B.subs(y,y+chosenroot))
    require(order_at(Ast,0) == p*ks[choice]//4 > p, name+' standardizing P translation')
    require(order_at(Bst,0) == q*ks[choice]//4 > q, name+' same Q translation')
    require(roots_partition(Ast) == roots_partition(A), name+' multiplicity partition invariant')
    require(s.expand(Ast-y**(3*p)) != 0, name+' cannot have GGV monomial coefficient')
    require(s.discriminant(Cactual.subs(y,y+chosenroot),y) == s.discriminant(Cactual,y), name+' C squarefree after translation')
    kzero = sum(k for k,root in zip(ks,roots) if root==0)
    nu = p*kzero//4
    print(name, 'ord_0(A_p)=', nu, 'st_10=', (p,nu), 'translate by', chosenroot,
          'new ord=', p*ks[choice]//4, 'root multiplicities=', [p*k//4 for k in ks if k])

# The actual triple row (0,0,3) has A_p=y^(3p), separately retained.
require(order_at(y**(3*p),0) == 3*p, 'triple leading root retained')

# C4: exact shape does not imply Keller.
R0 = x*(x*y**4-1)**3
R1 = y*(x*y**2-1)
H = s.expand(R0+R1**4-x**4*y**12)
Pg = s.expand(H**2+1)
Qg = s.expand(H**3+x+1)
for name, f, k in [('GGV-P',Pg,2), ('GGV-Q',Qg,3)]:
    polygon_check(name,f,[(0,0),(k,0),(4*k,12*k),(0,4*k)],(-2,1))
    chart_check(name,f,4*k)
    equal(face(f,(4,-1))[1],R0**k,name+' lower-right face')
    equal(face(f,(-2,1))[1],R1**(4*k),name+' upper-left face')
    equal(xleading(f,4*k),y**(12*k),name+' coefficient conclusion')
    require(face(f,(1,0))[2:] == ((4*k,12*k),(4*k,12*k)),name+' no right vertical edge')
    require(axis_degree(f)==k,name+' axis degree')
    require(directions(f)=={(4,-1),(-2,1),(-1,0),(0,-1)},name+' all four directions')
equal(bracket(Pg,Qg),-2*H*s.diff(H,y),'GGV control non-Keller determinant')
require(s.Poly(bracket(Pg,Qg),x,y).total_degree()>0,'GGV determinant nonconstant')

# Scalarized affine map and depression: the only possible root center is zero.
for degree in (3*p,3*q):
    coeff=s.Poly((y-c)**degree,y).coeff_monomial(y**(degree-1))
    equal(coeff,-degree*c,'depression fixes unique root center')

# GGV face eigenform, checked by differentiating with symbolic m and L.
m=s.symbols('m',positive=True,integer=True)
L=s.symbols('L',nonzero=True)
z=x*y**4
base=x*(z-L)**3
F=x*y*(z-L)*(5*L-4*z)/(5*m*L**2)
equal(m*bracket(F,base),base,'face eigenform all m,L')
require(face(F,(4,-1))[0]==3,'eigenform weighted degree')
require(face(F,(4,-1))[3]==(3,9),'eigenform endpoint')

print('PASS:',checks,'exact assertions. Universal results use the written proof, not this finite replay.')

# Supplementary independent oracle for the simultaneous upper-face argument.
T=s.symbols('T')
fa=T**3+2*T+1
ga=T**2-T+3
pa,qa=5,7
lhs=bracket(y**pa*fa.subs(T,x*y**2),y**qa*ga.subs(T,x*y**2))
rhs=y**(pa+qa+1)*(qa*s.diff(fa,T)*ga-pa*fa*s.diff(ga,T)).subs(T,x*y**2)
equal(lhs,rhs,'upper-face differential identity')
faceP=y**p*(x*y**2-1)**p
faceQ=y**q*(x*y**2-1)**q
equal(bracket(faceP,faceQ),0,'upper-face same cluster commutes')
require(s.expand(bracket(faceP,y**q*(x*y**2-2)**q))!=0,'upper-face different clusters do not commute')
print('FINAL PASS:',checks,'exact assertions including the upper-face audit.')
