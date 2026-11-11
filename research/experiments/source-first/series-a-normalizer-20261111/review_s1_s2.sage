# Independent review, scopes S1-S3: exact checks set up from the entry valuation only.
# Run: sage review_s1_s2.sage
from itertools import product

print('== S1: the ring {f in C[x,y] : v_E(f) >= 0} for y = t^2 + w t^3, t = 1/x ==')
Rxy.<x,y> = PolynomialRing(QQ)
Ltw.<t,w> = LaurentPolynomialRing(QQ)
def toE(f):                       # f(1/t, t^2 + w t^3) as a Laurent polynomial in t, w
    return sum(c * t^(-m.degree(x)) * (t^2 + w*t^3)^m.degree(y) for c, m in zip(f.coefficients(), f.monomials()))
def vE(f):
    g = toE(f)
    return min(e[0] for e in g.exponents())
gens = [y, x*y, x^2*y, x^3*y - x]
print('generators in the E-chart:', [toE(g) for g in gens])

# (a) brute force: dimension of the valuation ring in degree <= D against the subalgebra
D = 16
mons = [x^i*y^j for i in range(D+1) for j in range(D+1-i)]
rows = {}
for n, m in enumerate(mons):
    g = toE(m)
    for e, c in zip(g.exponents(), g.coefficients()):
        if e[0] < 0:
            rows.setdefault(e, {})[n] = c
M = matrix(QQ, len(rows), len(mons), sparse=True)
for i, (e, d) in enumerate(rows.items()):
    for n, c in d.items():
        M[i, n] = c
dimA = len(mons) - M.rank()
prods = []
for a, b, c, d in product(range(D+1), repeat=4):
    if a + 2*b + 3*c + 4*d <= D:
        prods.append(gens[0]^a * gens[1]^b * gens[2]^c * gens[3]^d)
idx = {m: n for n, m in enumerate(mons)}
N = matrix(QQ, len(prods), len(mons), sparse=True)
for i, f in enumerate(prods):
    assert f.degree() <= D
    for c, m in zip(f.coefficients(), f.monomials()):
        N[i, idx[m]] = c
print('degree <= %d: dim of valuation ring = %d, dim spanned by generator monomials = %d' % (D, dimA, N.rank()))

# (b) relations and smoothness of the embedded surface
S.<u0,u1,u2,u3> = PolynomialRing(QQ)
Mm = matrix(S, [[u0, u1, u2 - 1], [u1, u2, u3]])
Imin = S.ideal(Mm.minors(2))
T.<xx,yy,a0,a1,a2,a3> = PolynomialRing(QQ, order='degrevlex(2),degrevlex(4)')
Iel = T.ideal([a0 - yy, a1 - xx*yy, a2 - xx^2*yy, a3 - (xx^3*yy - xx)]).elimination_ideal([xx, yy])
Ker = S.ideal([S(str(g).replace('a', 'u')) for g in Iel.gens()])
print('kernel of C[u] -> C[x,y] equals the ideal of 2x2 minors:', Ker == Imin)
print('minor ideal prime:', Imin.is_prime(), ' dimension:', Imin.dimension())
Jac = matrix(S, [[g.derivative(v) for v in S.gens()] for g in Imin.gens()])
Sing = Imin + S.ideal(Jac.minors(2))
print('singular locus empty (unit ideal):', Sing.is_one())
print('matrix never zero on the surface (u0=u1=0,u2=1,u2=0,u3=0 inconsistent):',
      S.ideal([u0, u1, u2 - 1, u2, u3]).is_one())

# (c) general position (alpha2, alpha3): Jacobian order on E is 1 for every position
K.<al2,al3> = PolynomialRing(QQ)
LL.<tt,ww> = LaurentPolynomialRing(K)
X_ = tt^-1; Y_ = al2*tt + al3*tt^2 + ww*tt^3
print('dx^dy / dt^dw for general alpha:', X_.derivative(tt)*Y_.derivative(ww) - X_.derivative(ww)*Y_.derivative(tt))

# (d) translation x -> x + c preserves the ring
Rc.<c_,x_,y_> = PolynomialRing(QQ)
u = [y_, x_*y_, x_^2*y_, x_^3*y_ - x_]
sh = [g.subs({x_: x_ + c_}) for g in u]
print('translation check:', sh[1] == u[1] + c_*u[0], sh[2] == u[2] + 2*c_*u[1] + c_^2*u[0],
      sh[3] == u[3] + 3*c_*u[2] + 3*c_^2*u[1] + c_^3*u[0] - c_)

print()
print('== S2: the chart (r, v) ==')
F = Rxy.fraction_field()
X = x^3*y - x; z = x^2*y; s = X^2 - z
r_xy = F(s*(s+1)^2 / X^2); v_xy = F(X/(s+1))
print('r polynomial:', r_xy.denominator() == 1, ' total degree:', r_xy.numerator().degree())
print('r = ((z-1)^2 - y)(x X - 1)^2:', r_xy == ((z-1)^2 - y)*(x*X - 1)^2, '  v = x/(x X - 1):', v_xy == x/(x*X - 1))
rho = x^12*y^4 - 4*x^10*y^3 - 3*x^8*y^3 + 6*x^8*y^2 + 8*x^6*y^2 - 4*x^6*y + 3*x^4*y^2 - 7*x^4*y + x^4 - 4*x^2*y + 2*x^2 - y
print('r = rho + 1 (rho copied from pencil_A.log, position (0,1)):', r_xy == rho + 1)
# E-chart
Ftw.<t1,w1> = PolynomialRing(QQ); FF = Ftw.fraction_field()
sub = {x: 1/t1, y: t1^2 + w1*t1^3}
r_tw = FF(r_xy.numerator().subs(sub)); v_tw = FF(v_xy.numerator().subs(sub)/v_xy.denominator().subs(sub))
print('in the E-chart: r =', r_tw.numerator().factor(), '/', r_tw.denominator(), ';  v =', v_tw)
Rrv.<r,v> = PolynomialRing(QQ); Frv = Rrv.fraction_field()
j0 = r*v^4 + v^2 - 1
Xr = v + r*v^3; zr = Xr^2 - r*v^2
xr = Frv(Xr/(zr - 1)); yr = Frv(zr*(zr-1)^2/Xr^2)
print('x = v/j0:', xr == v/j0, '   y = j0^2((1+r v^2)^2 - r):', yr == j0^2*((1 + r*v^2)^2 - r))
print('round trip r(x(r,v),y(r,v)) = r, v(...) = v:',
      Frv(r_xy.numerator().subs({x: xr, y: yr})) == r,
      Frv(v_xy.numerator().subs({x: xr, y: yr})/v_xy.denominator().subs({x: xr, y: yr})) == v)
Jrv = xr.derivative(r)*yr.derivative(v) - xr.derivative(v)*yr.derivative(r)
print('dx^dy / dr^dv =', Jrv, '  equals j0:', Jrv == j0)
# generators of A as polynomials in p=r, q=r v, s=r v^2, X=r v^3+v
p_, q_, s_ = r, r*v, r*v^2
print('y  in C[r,rv,rv^2,X]:', Rrv(yr) == (zr - 1)^2 - s_*Xr^2 + 2*q_*Xr - p_)
print('xy in C[r,rv,rv^2,X]:', Rrv(xr*yr) == Xr*(zr - 1) - s_*Xr + q_)
print('z = X^2 - r v^2, X = r v^3 + v: polynomial by definition')
# image of the (r,v)-plane misses E' = {w = t}: on the image w - t = 1/v
print('w - t on the image:', Frv(Xr - 1/xr), ' (never zero)')
print('discriminant of j0 in v:', j0.discriminant(v).factor())

print()
print("== Lemma 3: membership of f = sum f_ij r^i v^j, j <= 3, by regularity along E' ==")
I_ = 4
names = ['c_%d_%d' % (i, j) for i in range(I_+1) for j in range(4)]
C = PolynomialRing(QQ, names); cg = C.gens_dict()
Lwu.<w2,u2_> = LaurentPolynomialRing(C)
rr = u2_^2*(w2*u2_ - 1); vv = u2_^-1         # r, v near E' = {u = 0}, u = w - t
f = sum(cg['c_%d_%d' % (i, j)] * rr^i * vv^j for i in range(I_+1) for j in range(4))
conds = [c for e, c in zip(f.exponents(), f.coefficients()) if e[1] < 0]
Ic = C.ideal(conds)
claimed = C.ideal([cg['c_0_3'], cg['c_0_2'], cg['c_1_3'] - cg['c_0_1']])
print("conditions for regularity along E':", Ic.groebner_basis())
print('equal to {f3(0)=f2(0)=0, f3\'(0)=f1(0)}:', Ic == claimed)

print()
print('== S3: the curve Z(3,4): x = eps^3, y = eps^-12/(1 + theta eps^4) ==')
P.<theta> = QQ[]; PS.<eps> = LaurentSeriesRing(P.fraction_field(), default_prec=40)
xz = eps^3; yz = eps^-12/(1 + theta*eps^4)
Xz = xz^3*yz - xz; zz = xz^2*yz
rz = ((zz - 1)^2 - yz)*(xz*Xz - 1)^2; vz = xz/(xz*Xz - 1)
print('r on Z(3,4): order', rz.valuation(), ' leading coefficient', rz[rz.valuation()])
print('v on Z(3,4): order', vz.valuation(), ' leading coefficient', vz[vz.valuation()])
print('(theta^3 is the coordinate of Z(3,4): the parametrization is 3:1, eps -> omega eps, theta -> theta/omega)')
for (a_, b_) in [(1, 1), (2, 3), (3, 4), (4, 5), (7, 9), (10, 13)]:
    xz = eps^a_; yz = eps^(-4*a_)/(1 + theta*eps^b_)
    Xz = xz^3*yz - xz; zz = xz^2*yz
    rz = ((zz - 1)^2 - yz)*(xz*Xz - 1)^2; vz = xz/(xz*Xz - 1)
    print('  Z(%d,%d): ord r = %d, ord v = %d' % (a_, b_, rz.valuation(), vz.valuation()))
# line at infinity: leading forms
print('leading form of r at the line at infinity:', r_xy.numerator().homogeneous_components()[16],
      '; v ~ x/(x^4 y): order of zero 4')
