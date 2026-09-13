#!/usr/bin/env python3
"""Exact behavioral controls for MC-6. No repository imports or file writes.

The source arguments are in candidate.md and dictionary.md. This checker
constructs actual functions and differentiates them; it does not certify
JC2 or substitute for the literature normalization theorem.
"""
import sympy as s

x, y, r, w, t, Z, u, v, Svar, Tvar = s.symbols('x y r w t Z u v Svar Tvar')
checks = 0


def require(condition, label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1
    print('PASS:', label)


def zero(expr, label):
    require(s.cancel(s.expand(expr)) == 0, label)


def jac(A, B, a=x, b=y):
    return s.expand(s.diff(A, a)*s.diff(B, b)-s.diff(A, b)*s.diff(B, a))


def face(poly, weights):
    terms = s.Poly(poly, x, y).terms()
    degree = max(sum(a*b for a, b in zip(mon, weights)) for mon, c in terms)
    return s.expand(sum(c*x**mon[0]*y**mon[1] for mon, c in terms
                        if sum(a*b for a, b in zip(mon, weights)) == degree))


def hull(points):
    pts = sorted(set(points))
    def cross(o, a, b):
        return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lower, upper = [], []
    for pnt in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], pnt) <= 0:
            lower.pop()
        lower.append(pnt)
    for pnt in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], pnt) <= 0:
            upper.pop()
        upper.append(pnt)
    return set(lower[:-1]+upper[:-1])


def check_polygon(poly, k, label):
    pp = s.Poly(poly, x, y)
    require(hull(pp.monoms()) == {(0, 0), (k, 0), (4*k, 12*k), (0, 4*k)},
            label+' full Newton polygon')
    zero(face(poly, (4, -1))-x**k*(x*y**4-1)**(3*k), label+' opposite face')
    zero(face(poly, (-2, 1))-(x*y**3-y)**(4*k), label+' source face')
    zero(pp.coeff_monomial(x**(4*k)*y**(12*k))-1, label+' corner')
    require(s.degree(poly.subs(y, 0), x) == k, label+' exact axis degree')


rxy = x*y**3-y
vxy = x*y**2
Hxy = s.expand(rxy**4-3*rxy**2*vxy+3*vxy**2-x)
Hrw = s.expand(Hxy.subs({x:w**2*(1+r*w), y:1/w}, simultaneous=True))
h = r**4-3*r**2+3
zero(Hrw-(r**4-3*r**3*w+3*r**2*w**2-3*r**2-r*w**3+6*r*w-w**2+3),
     'H exact source-chart substitution')
zero(Hrw.subs(w, 0)-h, 'H source boundary')
zero(face(Hxy, (4, -1))-x*(x*y**4-1)**3, 'H opposite face')
zero(face(Hxy, (-2, 1))-rxy**4, 'H source face')

# Constants ensure the origin is in both Newton supports and only translate
# the image cusp. They do not affect the Jacobian or either positive face.
Pcomp, Qcomp = Hxy**2+1, Hxy**3+1
check_polygon(Pcomp, 2, 'composition P')
check_polygon(Qcomp, 3, 'composition Q')
zero(jac(Pcomp, Qcomp), 'composition control has full Jacobian zero')
Ht = s.expand(Hxy.subs({x:t**-12+t**-10*Z, y:t**3}, simultaneous=True))
M = s.expand(t**6*Ht)
require(M.is_polynomial(t, Z), 'opposite H normalization is polynomial')
zero(M.subs(t, 0)-(Z**3+2), 'opposite H initial polynomial')
require(s.gcd(Z**3+2, 3*Z**2) == 1, 'opposite H initial roots are simple')
N = s.expand(t**12*(Ht**2+t**-12+t**-10*Z))
require(N.is_polynomial(t, Z), 'perturbed P opposite normalization is polynomial')
zero(N.subs(t, 0)-((Z**3+2)**2+1), 'perturbed P initial polynomial')
require(s.gcd(N.subs(t, 0), s.diff(N.subs(t, 0), Z)) == 1,
        'perturbed P has six simple next clusters')
zero((Z**3)**2-(Z**2)**3, 'terminal residues obey the cusp equation')
require(s.diff(Z**2, Z).subs(Z, 0) == s.diff(Z**3, Z).subs(Z, 0) == 0,
        'terminal cusp has a derivative zero')
zero(s.cancel(Z**3/Z**2)-Z, 'terminal cusp parametrization is primitive')

# Stronger source-polynomial, first-two-Jacobian-row control.
f, g = h**2, h**3+r**3
U = s.cancel(s.diff(f, r)/r)
V = s.cancel(s.diff(g, r)/r)
Ws = s.expand(s.diff(U, r)*V-U*s.diff(V, r))
zero(s.gcd(s.diff(f, r), s.diff(g, r))-r, 'source derivative gcd is exactly r')
require(s.gcd(U, V) == 1, 'reduced source derivatives are coprime')
zero(Ws.subs(r, 0)-108, 'source cusp reduced Wronskian')
zero(s.Poly(f-f.subs(r, 0), r).coeff_monomial(r**2)+18,
     'source cusp first order is two')
Gtrans = s.expand(g-g.subs(r, 0)-s.Rational(9, 2)*(f-f.subs(r, 0)))
require(s.Poly(Gtrans, r).terms()[-1] == ((3,), s.Integer(1)),
        'source cusp transverse order is three')
require(s.Poly(s.gcd(s.Poly(f.subs(r, Z)-f, Z, domain=s.QQ.frac_field(r)),
                        s.Poly(g.subs(r, Z)-g, Z, domain=s.QQ.frac_field(r))), Z)
        .degree() == 1, 'primitive boundary field via independent polynomial gcd')

A = s.expand((1-s.Rational(3, 4)*r)*U)
B = s.expand((1-s.Rational(3, 4)*r)*V)
a = s.expand(A-s.expand(Hrw**2).coeff(w, 1))
b = s.expand(B-s.expand(Hrw**3).coeff(w, 1))


def lift1_xy(poly):
    poly = s.Poly(poly, r)
    a0 = poly.coeff_monomial(1)
    tail = s.div(poly-s.Poly(a0, r), s.Poly(r, r))[0].as_expr()
    return (vxy-1)*tail.subs(r, rxy)+a0*x*y


def lift2_xy(poly):
    poly = s.Poly(poly, r)
    a0, a1 = poly.coeff_monomial(1), poly.coeff_monomial(r)
    tail = s.div(poly-s.Poly(a0+a1*r, r), s.Poly(r**2, r))[0].as_expr()
    return (vxy-1)**2*tail.subs(r, rxy)+(a0+a1*rxy)*x


# These signs implement EV-UD=(J_old,1-108)/(2r).
E = -(144*r**5-115*r**4-432*r**3+276*r**2+216*r-117)/4
D = -s.Rational(3, 32)*(960*r**9-860*r**8-5760*r**7+4704*r**6+
                       13824*r**5-9996*r**4-15552*r**3+9504*r**2+5169*r-3108)
Pxy = s.Poly(Hxy**2+lift1_xy(a)+lift2_xy(E), x, y).as_expr()
Qxy = s.Poly(Hxy**3+rxy**3+lift1_xy(b)+lift2_xy(D), x, y).as_expr()
F = s.expand(Pxy.subs({x:w**2*(1+r*w), y:1/w}, simultaneous=True))
G = s.expand(Qxy.subs({x:w**2*(1+r*w), y:1/w}, simultaneous=True))
require(F.is_polynomial(r, w) and G.is_polynomial(r, w),
        'strong control descends in both source charts')
check_polygon(Pxy, 2, 'strong P')
check_polygon(Qxy, 3, 'strong Q')
zero(F.subs(w, 0)-f, 'strong P boundary')
zero(G.subs(w, 0)-g, 'strong Q boundary')
zero(F.coeff(w, 1)-A, 'strong P first row')
zero(G.coeff(w, 1)-B, 'strong Q first row')
JF = jac(F, G, r, w)
zero(JF.coeff(w, 0), 'strong control full row zero vanishes')
zero(JF.coeff(w, 1)-108, 'strong control full row one is 108')
zero(JF.coeff(w, 2).subs(r, 0)+s.Rational(1683, 8),
     'first failed full determinant row has explicit nonzero coefficient')
Fdep = s.expand(F.subs(r, r+s.Rational(3, 4)*w))
Gdep = s.expand(G.subs(r, r+s.Rational(3, 4)*w))
zero(Fdep.coeff(w, 1)-U, 'depressed multiplier L=1 in F')
zero(Gdep.coeff(w, 1)-V, 'depressed multiplier L=1 in G')
zero(-108+Ws-2*r*(Fdep.coeff(w, 2)*V-U*Gdep.coeff(w, 2)),
     'full polynomial cusp multiplier congruence')
require(s.degree(F, w) == 6 and s.degree(G, w) == 9,
        'strong full-field extension degree divides three')
Remainder = s.expand(F-Hrw**2).subs(r, 1)
Hr1 = Hrw.subs(r, 1)
zero(Hr1.coeff(w, 3)*Remainder.coeff(w, 2)-
     Hr1.coeff(w, 2)*Remainder.coeff(w, 3)-s.Rational(157, 2),
     'degree-three common polynomial right factor obstruction')
# A second exact, independent witness for the generic field identity.
F1, G1 = F.subs(r, 1), G.subs(r, 1)
FP = s.div(s.Poly(F1-F1.subs(w, 2), w), s.Poly(w-2, w))[0]
GP = s.div(s.Poly(G1-G1.subs(w, 2), w), s.Poly(w-2, w))[0]
require(s.gcd(FP, GP).degree() == 0,
        'generic original-field attachment exact specialization witness')
Ppoly, Qpoly = s.Poly(Pxy, x, y), s.Poly(Qxy, x, y)
Jpoly = Ppoly.diff(x)*Qpoly.diff(y)-Ppoly.diff(y)*Qpoly.diff(x)
zero(Jpoly.as_expr().subs({x:w**2*(1+r*w), y:1/w}, simultaneous=True)+JF/w,
     'full actual-polynomial differentiation matches source chain rule')
zero(Pxy.subs(y, 0)-(x**2+s.Rational(117, 4)*x-60),
     'strong original P axis certificate')
zero(Qxy.subs(y, 0)-(-x**3+s.Rational(2331, 8)*x-s.Rational(1707, 2)),
     'strong original Q axis certificate')
zero(s.diff(Pxy, y).subs(y, 0)-(18*x-48), 'strong original Py axis certificate')
zero(s.diff(Qxy, y).subs(y, 0)-(s.Rational(10323, 32)*x-s.Rational(4113, 4)),
     'strong original Qy axis certificate')
require(Jpoly.total_degree() > 0, 'strong control fails full constant Jacobian')
print('INFO: strong control original Jacobian degree:', Jpoly.total_degree())
print('INFO: strong control J(0,0), J(1,0):',
      Jpoly.eval({x:0, y:0}), Jpoly.eval({x:1, y:0}))
print('INFO: first nonzero chart error after 108*w:',
      next(k for k in range(2, s.degree(JF, w)+1) if JF.coeff(w, k) != 0))

# Required max-branch control, with explicit field recovery.
Pc = rxy**8+(vxy-1)
Qc = x-rxy**12
Fc = r**8+r*w
Gc = w**2*(1+r*w)-r**12
zero(Pc.subs({x:w**2*(1+r*w), y:1/w}, simultaneous=True)-Fc,
     'max control source polynomial P')
zero(Qc.subs({x:w**2*(1+r*w), y:1/w}, simultaneous=True)-Gc,
     'max control source polynomial Q')
zero(s.cancel(r/(Fc-r**8))-1/w, 'max control recovers y from r,P')
zero((vxy-1)**3+(vxy-1)**2-x*rxy**2, 'max control integral ring relation')
require(s.Poly(jac(Pc, Qc), x, y).total_degree() > 0,
        'max control remains non-Keller')

# This max-control branch has P polar and Q identically zero; it is not
# a generic P=s branch and has no nonconstant Q term for the trace formula.
unit_equation = Z**3-t**14*Z-1
zero(t**36*Z**3*Gc.subs({r:t**-3, w:t**-11/Z}, simultaneous=True)+unit_equation,
     'max control finite-Q branch unit equation')
zero(s.diff(unit_equation, Z).subs({t:0, Z:1})-3,
     'max control branch has a simple unit lift')
zero(Fc.subs({r:t**-3, w:t**-11/Z}, simultaneous=True)-(t**-24+t**-14/Z),
     'max control P is polar on that finite-Q branch')

# Exact full chart determinant with a cusp, failing original polynomiality.
Fcus, Gcus = r**2+w, r**3+s.Rational(3, 2)*r*w
zero(jac(Fcus, Gcus, r, w)+s.Rational(3, 2)*w,
     'canonical cusp has full chart determinant -3w/2')
require(not Fcus.subs({r:rxy, w:1/y}, simultaneous=True).is_polynomial(x, y),
        'canonical exact cusp fails original polynomial descent')

# Rational Keller graph control; global original polynomiality fails.
Pr = x**3*y**6-x**2*y**3
Qr = 1/(x*y**2)
zero(jac(Pr, Qr)-1, 'rational graph control has exact Jacobian one')
zero(Pr.subs({x:t**-3*Z, y:t}, simultaneous=True)-t**-3*Z**2*(Z-1),
     'rational graph control polar face')
zero(Qr.subs({x:t**-3*Z, y:t}, simultaneous=True)-t/Z,
     'rational graph control finite Q at Z=1')
require(not Qr.is_polynomial(x, y), 'rational graph control fails polynomiality')

# The minimal birational normalized boundary control.
zero(jac(w, r*w, r, w)+w, 'minimal normalized control has Jacobian -w')
zero(s.cancel((r*w)/w)-r, 'minimal normalized control recovers r rationally')

# Genuine automorphism; all four inverse identities are independently checked.
Pa, Qa = x+y**3, y+(x+y**3)**2
g1, g2 = Svar-(Tvar-Svar**2)**3, Tvar-Svar**2
zero(jac(Pa, Qa)-1, 'triangular automorphism Jacobian one')
zero(g1.subs({Svar:Pa, Tvar:Qa}, simultaneous=True)-x, 'automorphism first inverse x')
zero(g2.subs({Svar:Pa, Tvar:Qa}, simultaneous=True)-y, 'automorphism first inverse y')
zero(Pa.subs({x:g1, y:g2}, simultaneous=True)-Svar, 'automorphism second inverse P')
zero(Qa.subs({x:g1, y:g2}, simultaneous=True)-Tvar, 'automorphism second inverse Q')

# Exact normalization-map Jacobian, not a library/version assertion.
zero(jac(u**-1, u**4*v, u, v)+u**2, 'GGHV birational map has Jacobian -u^2')
zero(jac(t**3, t**-1*Z, t, Z)-3*t, 'literal cubic cover has Jacobian 3t')
print('PASS:', checks, 'behavioral checks; no JC2 or gcd-16 exclusion asserted.')
