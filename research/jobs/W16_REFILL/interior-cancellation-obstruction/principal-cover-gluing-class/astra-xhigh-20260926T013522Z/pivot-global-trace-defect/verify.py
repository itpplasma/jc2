#!/usr/bin/env python3
"""Exact behavioral controls for the relative de Rham mechanism; no source search."""
import json
import sympy as s

x, y, u, c = s.symbols('x y u c')

def zero(expr):
    assert s.cancel(expr) == 0, expr

def jac(f, g, v, w):
    return s.expand(s.diff(f, v)*s.diff(g, w)-s.diff(f, w)*s.diff(g, v))

# Actual polynomial source positive control: a nonlinear automorphism.
P, Q = x, y+x**2
kappa = jac(P, Q, x, y)
assert kappa == 1
DP = lambda f: jac(f, Q, x, y)/kappa
DQ = lambda f: jac(P, f, x, y)/kappa
polynomials = [s.Integer(1), x**2*y+3*y**3, x**5-2*x*y**2+7]
for h in polynomials:
    I = s.integrate(h, x)
    aa, bb = I*DP(y), I*DQ(y)
    zero(aa*s.diff(P, x)+bb*s.diff(Q, x))
    zero(aa*s.diff(P, y)+bb*s.diff(Q, y)-I)
    zero(DP(bb)-DQ(aa)-h)
    zero(DP(DQ(h))-DQ(DP(h)))
# Polynomial gauge additions preserve the relative connecting class.
gauge = x**3*y+y**4
zero(DP(DQ(gauge))-DQ(DP(gauge)))
# Mutation: using coordinate partials as the target frame ignores the shear.
mutated_curl = s.diff(DQ(gauge), x)-s.diff(DP(gauge), y)
assert s.expand(mutated_curl) != 0

# Sharp finite quotient germ. All calculations are over QQ, with u inverted
# only for rational target-frame coefficients. Formal conclusions use orders.
F, G = c**4+4*u*c, c**6+6*u*c**3+6*u**2
j = jac(F, G, u, c)
assert j == -48*u**2
DF = lambda f: s.cancel(jac(f, G, u, c)/j)
DG = lambda f: s.cancel(jac(F, f, u, c)/j)
eta_u, eta_c = -c/2, u/2
assert s.diff(eta_c, u)-s.diff(eta_u, c) == 1
for coefficient in [eta_u, eta_c]:
    zero(-coefficient.subs({u:-u, c:-c}, simultaneous=True)-coefficient)
a = s.cancel((eta_u*s.diff(G, c)-eta_c*s.diff(G, u))/j)
b = s.cancel((s.diff(F, u)*eta_c-s.diff(F, c)*eta_u)/j)
zero(a-(c**6+4*u*c**3+2*u**2)/(16*u**2))
zero(b+(c**4+2*u*c)/(24*u**2))
zero(a*s.diff(F, u)+b*s.diff(G, u)-eta_u)
zero(a*s.diff(F, c)+b*s.diff(G, c)-eta_c)
zero(DF(b)-DG(a)-1/j)
# Nonzero canonical functional lambda: constant coefficient on cover top forms.
# All formal invariant functions have no linear term. Their wedges with dF,dG
# therefore have zero constant coefficient (universal order proof in result).
for generator in [u**2, u*c, c**2]:
    for target in [F, G]:
        assert jac(generator, target, u, c).subs({u:0,c:0}) == 0
assert (s.diff(eta_c,u)-s.diff(eta_u,c)).subs({u:0,c:0}) == 1
# A direct polar witness: the cover cannot be the polynomial Keller source.
zero(DF(u)+(c**5+3*u*c**2)/(8*u**2))
assert s.cancel(u**2*DF(u)).subs(u,0) == -c**5/8
# Invariant same-field localization still has rational, not polynomial, targets.
aa, bb = s.symbols('a b')
Fi, Gi = bb**4/aa**2+4*bb, bb**6/aa**3+6*bb**3/aa+6*aa
zero(Fi.subs({aa:u**2,bb:u*c})-F)
zero(Gi.subs({aa:u**2,bb:u*c})-G)
zero(jac(Fi, Gi, aa, bb)+24)
assert s.cancel(aa**2*Fi).subs(aa,0) == bb**4
assert s.cancel(aa**3*Gi).subs(aa,0) == bb**6

# Globalization: the invariant cone is monogenic finite over the target.
d, FF, GG = s.symbols('d F G')
H = d**4-6*FF*d**2+8*GG*d-3*FF**2
zero(H.subs({d:c**2,FF:F,GG:G}))
zero(s.diff(H,d).subs({d:c**2,FF:F,GG:G})-48*u**2)
b_from = (FF-d**2)/4
a_from = GG/6+d**3/12-FF*d/4
zero(48*(a_from*d-b_from**2)-H)
# The exact derivative image ideal is the vertex ideal, globally.
brackets = [jac(v,t,u,c) for v in [u**2,u*c,c**2] for t in [F,G]]
def invariant(f):
    out = 0
    for (i,k), coef in s.Poly(f,u,c,domain=s.QQ).terms():
        assert (i+k)%2 == 0
        out += coef*aa**(i//2)*d**(k//2)*bb**(i%2)
    return s.expand(out)
ideal = s.groebner([aa*d-bb**2]+[invariant(t) for t in brackets],aa,bb,d,
                  domain=s.QQ,order='lex')
assert [p.as_expr() for p in ideal.polys] == [aa,bb,d]
# Both target derivations commute and are regular on QQ[a,a^-1,b].
DFF = lambda h: s.cancel(jac(h,Gi,aa,bb)/(-24))
DGG = lambda h: s.cancel(jac(Fi,h,aa,bb)/(-24))
for h in [aa,bb,1/aa]:
    zero(DFF(DGG(h))-DGG(DFF(h)))
    for val in [DFF(h),DGG(h)]:
        den = s.fraction(val)[1]
        assert not den.has(bb)

print(json.dumps({
    'status':'PASS', 'field':'QQ',
    'positive_source':'P=x, Q=y+x^2; polynomial homotopy and gauge identities',
    'negative_germ':{'jacobian':str(j),'primitive_coefficients':[str(a),str(b)],
                     'lambda_of_d_eta':1,'lambda_annihilates_derivative_module':True,
                     'cover_derivative_pole':str(DF(u))},
    'mutations_rejected':['coordinate derivatives substituted for target frame',
                          'ambient de Rham acyclicity forces relative class zero'],
    'same_field_localization_jacobian':-24,
    'global_finite_presentation':str(H),
    'global_trace_denominator': '48*a',
    'global_defect_ideal':['a','b','d'],
    'global_defect_length':1,
    'scope':'Exact identity controls; no finite search proves the universal theorem.'
},indent=2))
