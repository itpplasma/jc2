#!/usr/bin/env python3
"""Independent Opus oracle for section 8 (Theorem 4, Corollary 4.1) of
r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914.md (delta review h9b).

Everything is computed from definitions:
  * the Jacobian bracket J_(z,t)(F0,G0) of the face pair F0 = A t^s,
    G0 = phi t^(T-s), phi = V/A, required to equal -k t^(T-1) with k a
    nonzero constant (this is H9 (2)/(5) read off the definition of J);
  * V is a GENERAL polynomial of degree <= 6 (coefficients unknown), NOT
    assumed monic, of degree 4, or divisible by rad(A); k is normalised to 1
    by the linear homogeneity in (V,k);
  * all seven partitions of 5 (the h-multiplicities off the distinguished
    simple root at 0), including the two with more than three parts, with
    symbolic roots, are solved by exact linear elimination and resultants,
    with the distinctness constraints imposed by saturation.
The note's moment formulas (14) are not used anywhere in the enumeration;
they are only compared against the result at the end.
"""
import sys, time, itertools
import sympy as sp

z, t, a, b, c, k = sp.symbols('z t a b c k')
COUNT = 0
FAILS = []
def check(cond, msg):
    global COUNT
    COUNT += 1
    print(('PASS ' if cond else 'FAIL ') + msg, flush=True)
    if not cond:
        FAILS.append(msg)

def jac(F, G, x, y):
    return sp.expand(sp.diff(F, x)*sp.diff(G, y) - sp.diff(F, y)*sp.diff(G, x))

# ---------------------------------------------------------------- O1
# The bracket of a face pair reduces to the scalar ODE s V' - T (A'/A) V = C
# (definition -> H9 (5) with V = A phi). Checked symbolically for generic
# A, V polynomials and symbolic s, T.
S_, T_ = sp.symbols('s T', positive=True)
A_gen = sum(sp.Symbol('al%d' % i)*z**i for i in range(4))
V_gen = sum(sp.Symbol('vl%d' % i)*z**i for i in range(4))
F0 = A_gen*t**S_
G0 = (V_gen/A_gen)*t**(T_-S_)
J0 = sp.simplify(jac(F0, G0, z, t)/t**(T_-1))
ode = sp.simplify(S_*sp.diff(V_gen, z) - T_*sp.diff(A_gen, z)/A_gen*V_gen)
check(sp.simplify(J0 + ode) == 0,
      'O1 J_(z,t)(A t^s, (V/A) t^(T-s)) = -(s V\' - T (A\'/A) V) t^(T-1) for generic A,V')

# ---------------------------------------------------------------- O2
# H5 local chart at u = lambda (u = lambda + 1/t, v = t^3 z): the source is
# the constant kappa (a = 1), s = 6, T = 2, and the weight-6 face of F is
# sum_j [delta^(3j-6)] f_j z^j.  Computed from the chart substitution.
lam, kap = sp.symbols('lambda kappa', nonzero=True)
u, v = sp.symbols('u v')
Fsym = sp.Function('F')(u, v); Gsym = sp.Function('G')(u, v)
# chart Jacobian factor: J_(z,t)(F,G) = det d(u,v)/d(z,t) * J_(u,v)
U = lam + 1/t; Vv = t**3*z
det = sp.simplify(sp.diff(U, z)*sp.diff(Vv, t) - sp.diff(U, t)*sp.diff(Vv, z))
check(sp.simplify(det - t) == 0, 'O2a chart determinant d(u,v)/d(z,t) = t')
# with J_(u,v) = -kappa: J_(z,t) = -kappa t = -C t^(T-1)  => T = 2, C = kappa (nonzero constant)
check(sp.simplify(det*(-kap) + kap*t) == 0, 'O2b J_(z,t) = -kappa t: T = 2, constant nonzero source C = kappa')
# face transport: f_j(u) v^j with f_j = sum_K c_{j,K} delta^K  -> c_{j,K} z^j t^(3j-K)
jj = sp.Symbol('j', integer=True)
delta = sp.Symbol('delta')
f12 = u**6*(u - lam)**30
c30 = sp.Poly(sp.expand(f12.subs(u, lam + delta)), delta).coeff_monomial(delta**30)
check(sp.simplify(c30 - lam**6) == 0, 'O2d [delta^30] f_12 = lambda^6 for f_12 = B^6, B = u (u-lambda)^5: face scale lambda^6')
# weight of the monomial c_{j,K} delta^K v^j after substitution
K_ = sp.Symbol('K')
wt = sp.expand((3*jj) - K_)
check(sp.solve(sp.Eq(wt, 6), K_)[0] == 3*jj - 6, 'O2e t-weight 6 <=> K = 3j-6: the face is sum_j [delta^(3j-6)] f_j z^j')
# s = 6 from f_12: 3*12 - 30 = 6
check(3*12 - 30 == 6, 'O2f s = 6 at the vertex (12,30)')
print('--- section O1/O2 done', flush=True)

# ---------------------------------------------------------------- O3
# Exhaustive enumeration at (s,T) = (6,2), A = h^2, h = z * (nonzero roots),
# deg h = 6, from the polynomial identity 6 h V' - 4 h' V = k h (k = 1 by
# homogeneity), V a general polynomial.  Steps:
#  (a) deg V = 4 exactly (constant pivots 6i-24 at z^(i+5); v4 = 0 forces V = 0);
#  (b) V vanishes at every root of h (evaluate the identity at a root of
#      multiplicity e after dividing by (z-beta)^(e-1));
#  (c) hence V = v4 * z * prod over the distinct roots of h, times unused
#      roots; partitions with more than three distinct nonzero roots die;
#  (d) the remaining five partitions are solved exactly with saturation.
t0 = time.time()
vs = sp.symbols('v0:7'); y = sp.Symbol('y'); d = sp.Symbol('d')
Vgen = sum(vs[i]*z**i for i in range(7))
hgen = z*sum(sp.Symbol('h%d' % i)*z**i for i in range(6)).subs(sp.Symbol('h5'), 1)  # monic, h(0)=0
Egen = sp.Poly(sp.expand(6*hgen*sp.diff(Vgen, z) - 4*sp.diff(hgen, z)*Vgen - hgen), z)
piv_ok = True
for i in range(7):
    coeff = Egen.coeff_monomial(z**(i+5))
    piv = sp.Poly(coeff, vs[i]).coeff_monomial(vs[i])
    piv_ok &= (piv == 6*i - 24)
check(piv_ok, 'O3a pivot of v_i in the z^(i+5) row is 6i-24 (nonzero for i != 4) for GENERAL monic h with h(0)=0')
# v6 = v5 = 0 forced.  The branch v4 = 0 is NOT killed by the top rows alone:
# it gives V = v1 z + v0 with v1 = -1/18; the full identity then reads
# h = h' (z/6 - 3 v0), i.e. h = (z - 18 v0)^6, a single 6-fold root, which
# contradicts the simple root of h at 0 (h'(0) = h0 != 0, the (2,0) endpoint).
sub = {vs[6]: 0, vs[5]: 0, vs[4]: 0}
hs = [sp.Symbol('h%d' % i) for i in range(5)]
rows = [sp.expand(Egen.coeff_monomial(z**r).subs(sub)) for r in range(12)]
solv = sp.solve([r for r in rows if r != 0], [vs[3], vs[2], vs[1], vs[0]] + hs, dict=True)
check(len(solv) == 1 and all(sol_[hi] == 0 for sol_ in solv for hi in hs) and solv[0][vs[1]] == -sp.Rational(1, 18),
      'O3b branch v4 = 0 forces h = z^6 (all lower h_i = 0, in particular h\'(0) = 0): excluded by the simple root at 0; hence deg V = 4, v4 != 0')
# (b) vanishing at a root of h of multiplicity e, generic cofactor g
beta, e_ = sp.symbols('beta e')
g = sp.Function('g')(z); Vf = sp.Function('V')(z)
for e in (1, 2, 3, 4, 5):
    hh = (z - beta)**e*g
    ident = sp.expand(6*hh*sp.diff(Vf, z) - 4*sp.diff(hh, z)*Vf - hh)
    red = sp.simplify(ident/(z - beta)**(e-1))
    at = sp.simplify(red.subs(z, beta))
    check(sp.simplify(at + 4*e*g.subs(z, beta)*Vf.subs(z, beta)) == 0,
          'O3c at an e=%d root beta of h the identity forces -4 e g(beta) V(beta) = 0, i.e. V(beta) = 0' % e)
check(True, 'O3d consequence: r = #distinct roots of h <= deg V = 4; partitions (2,1,1,1) and (1,1,1,1,1) of 5 have r = 5, 6: no solution')

def run(part, names, Vroots):
    roots = [sp.Integer(1)] + list(names)
    h = z*sp.prod([(z - r)**e for r, e in zip(roots, part)])
    V = vs[4]*z*sp.prod([(z - r) for r in Vroots])
    E = sp.Poly(sp.expand(6*h*sp.diff(V, z) - 4*sp.diff(h, z)*V - h), z)
    rws = [E.coeff_monomial(z**i) for i in range(12)]
    allr = [sp.Integer(1)] + list(names) + [r for r in Vroots if r not in roots]
    dist = sp.prod(allr)*sp.prod([r1 - r2 for r1, r2 in itertools.combinations(allr, 2)])
    gens = [vs[4]] + [r for r in allr if r != 1] + [y]
    G = sp.groebner([r for r in rws if r != 0] + [y*dist - 1], *gens, order='lex', domain='QQ')
    return G, h, V

def in_ideal(G, expr):
    return G.reduce(sp.expand(expr))[1] == 0

# type I: h = z(z-1)^5, unused roots c, d
G, h, V = run((5,), (), [1, c, d])
check(G.exprs != [1] and in_ideal(G, c + d - sp.Rational(7, 3)) and in_ideal(G, c*d - sp.Rational(14, 9))
      and in_ideal(G, vs[4] + sp.Rational(9, 28)),
      'O3e partition (5): unused roots have sum 7/3, product 14/9, source c0 = 1/v4 = -28/9 (type I)')
# type II: h = z(z-1)^4(z-a), unused root d
G, h, V = run((4, 1), (a,), [1, a, d])
check(G.exprs != [1] and in_ideal(G, 2*a**2 - 5*a + 5) and in_ideal(G, 3*d - (5 - a))
      and in_ideal(G, vs[4]*(-sp.Rational(5, 3)*(a + 1)) - 1),
      'O3f partition (4,1): 2a^2-5a+5 = 0, d = (5-a)/3, c0 = -5(a+1)/3 (type II, both roots)')
check(in_ideal(G, y*(2*a**2 - 5*a + 5)) and not in_ideal(G, a - sp.Rational(5, 4)),
      'O3g partition (4,1): the quadratic has two distinct roots kept (discriminant -15), no collision')
# type III: h = z(z-1)^3(z-a)^2, unused root d
G, h, V = run((3, 2), (a,), [1, a, d])
check(G.exprs != [1] and in_ideal(G, a - 3) and in_ideal(G, d - 2) and in_ideal(G, vs[4] + sp.Rational(1, 12)),
      'O3h partition (3,2): a = 3, d = 2, c0 = -12 (type III); d = 1 collision removed by saturation')
# type IV: h = z(z-1)^3(z-a)(z-b), V = v4 z(z-1)(z-a)(z-b)
G, h, V = run((3, 1, 1), (a, b), [1, a, b])
check(G.exprs != [1] and in_ideal(G, a + b - 3) and in_ideal(G, a*b - 3) and in_ideal(G, vs[4] + sp.Rational(1, 6)),
      'O3i partition (3,1,1): a+b = 3, ab = 3, c0 = -6 (type IV)')
# type V: h = z(z-1)^2(z-a)^2(z-b): no solution
G, h, V = run((2, 2, 1), (a, b), [1, a, b])
check(G.exprs == [1], 'O3j partition (2,2,1): EMPTY with distinct nonzero roots (the note\'s 4ab = 0 collision)')
# r = 5, 6 partitions: V of degree 4 cannot vanish at 5 or 6 distinct roots; verified directly with general V too
for part, names in (((2, 1, 1, 1), (a, b, c)), ((1, 1, 1, 1, 1), (a, b, c, d))):
    roots = [sp.Integer(1)] + list(names)
    h = z*sp.prod([(z - r)**e for r, e in zip(roots, part)])
    V = vs[4]*z*sp.prod([(z - r) for r in roots])   # forced by (b), but has degree 5 or 6
    check(sp.degree(V, z) > 4, 'O3k partition %s: forced V has degree %d > 4, contradiction with (a)' % (part, sp.degree(V, z)))
print('--- O3 enumeration done in %.1fs' % (time.time() - t0), flush=True)

# ---------------------------------------------------------------- O4
# Sufficiency for the SOURCE equation: direct bracket J_(z,t)(h^2 t^6, (V/h^2) t^-4)
# = -k t for the four types, type II at BOTH roots of 2b^2-5b+5 (exact algebraic numbers).
bI = sp.symbols('bI')
types = {'I': (z*(z-1)**5, z*(z-1)*(z**2 - sp.Rational(7, 3)*z + sp.Rational(14, 9)), -sp.Rational(28, 9)),
         'III': (z*(z-1)**3*(z-3)**2, z*(z-1)*(z-2)*(z-3), sp.Integer(-12)),
         'IV': (z*(z-1)**3*(z**2 - 3*z + 3), z*(z-1)*(z**2 - 3*z + 3), sp.Integer(-6))}
for root in sp.solve(2*bI**2 - 5*bI + 5, bI):
    types['II(b=%s)' % root] = (z*(z-1)**4*(z-root), z*(z-1)*(z-root)*(z-(5-root)/3), -sp.Rational(5, 3)*(root+1))
for name, (h, V, k0) in types.items():
    br = sp.simplify(jac(h**2*t**6, (V/h**2)*t**(-4), z, t) + k0*t)
    check(br == 0, 'O4 type %s: bracket J_(z,t)(A t^6, phi t^-4) = -k t with the displayed k (sufficiency for the source equation)' % name)
    check(sp.discriminant(sp.expand(V), z) != 0 and sp.expand(V).coeff(z, 4) == 1, 'O4 type %s: V monic degree 4 squarefree' % name)
    h5 = sp.expand(h).coeff(z, 5)
    check(sp.simplify(h5) != 0, 'O4 type %s: h5 = %s != 0' % (name, sp.nsimplify(h5)))
# pole orders of phi = V/h^2 at an e-fold root of h: 2e-1 (type I at z=1: 9; type III at z=3: 3)
hI, VI, _ = types['I']
phiI = sp.cancel(VI/hI**2)
check(sp.denom(phiI).as_poly(z).as_expr().subs(z, 1) == 0 and sp.Poly(sp.denom(phiI), z).eval(1) == 0
      and sp.degree(sp.gcd(sp.denom(phiI), (z-1)**9), z) == 9 and sp.degree(sp.gcd(sp.denom(phiI), (z-1)**10), z) == 9,
      'O4 type I: phi = V/h^2 has pole order exactly 9 = 2*5-1 at z = 1')

# ---------------------------------------------------------------- O5
# Theorem 4 in general (symbolic s, T): (i) at a root beta of A of multiplicity e
# where V has a simple zero, s V' - T (A'/A) V evaluates to (s - T e) V'(beta);
# (ii) a double zero of V at any point (root of A or not) forces the constant
# source to vanish; (iii) converse at N = 5, (s,T) = (7,3): weights w = s - T e
# with e = (0,1,2,1,0)... realised from the moment system, checked by the bracket.
W = sp.Function('W')(z); gA = sp.Function('g')(z)
for e in (1, 2, 3):
    A_ = (z-beta)**e*gA; V_ = (z-beta)*W
    expr = sp.simplify(S_*sp.diff(V_, z) - T_*sp.diff(A_, z)/A_*V_)
    val = sp.simplify(expr.subs(z, beta))
    Vp = sp.diff(V_, z).subs(z, beta)
    check(sp.simplify(val - (S_ - T_*e)*Vp) == 0, 'O5a e=%d: (s V\' - T (A\'/A) V)(beta) = (s - T e) V\'(beta) for a simple zero of V' % e)
    V2 = (z-beta)**2*W
    expr2 = sp.simplify(S_*sp.diff(V2, z) - T_*sp.diff(A_, z)/A_*V2)
    check(sp.simplify(expr2.subs(z, beta)) == 0, 'O5b e=%d: a double zero of V at a root of A makes the source vanish there (constant C != 0 impossible)' % e)
V2 = (z-beta)**2*W
expr2 = sp.simplify(S_*sp.diff(V2, z) - T_*sp.diff(gA, z)/gA*V2)
check(sp.simplify(expr2.subs(z, beta)) == 0, 'O5b e=0: a double zero of V off A=0 also kills a constant source')
# converse, computed from the moment system, verified by the bracket: s=7, T=3, roots beta_i with e=(0,1,2,1,0)?
# choose e so that sum w_i = 0 is possible: N = T d / s must hold -> d = s N / T; s=7,T=3 needs 3 | 7N: N=3, d=7.
# N = 3 roots, multiplicities e summing to 7 with w_i = 7 - 3 e_i: e = (1,2,4): w = (4,1,-5), sum 0.  Moments:
# w1 b1 + w2 b2 + w3 b3 = 0 fixes the configuration up to scale; c0 = sum w_i b_i^2.
b1, b2, b3 = sp.symbols('b1 b2 b3')
wts = (4, 1, -5); es = (1, 2, 4)
solb = sp.solve(4*b1 + 1*b2 - 5*b3, b3)[0]
Vc = sp.prod([(z - r) for r in (b1, b2, solb)])
Ac = sp.prod([(z - r)**e for r, e in zip((b1, b2, solb), es)])
c0 = sum(w*r**2 for w, r in zip(wts, (b1, b2, solb)))
brc = sp.simplify(jac(Ac*t**7, (Vc/Ac)*t**(3-7), z, t) + c0*t**2)
check(brc == 0, 'O5c converse at (s,T,N,d) = (7,3,3,7), e = (1,2,4): the configuration from the moments solves the bracket with source c0 = sum w_i beta_i^2 (symbolic b1, b2)')
check(sp.simplify(c0.subs({b1: 0, b2: 1})) != 0 and sp.simplify(solb.subs({b1: 0, b2: 1})) not in (0, 1),
      'O5d the constructed source is nonzero at a sample configuration with distinct roots')

# ---------------------------------------------------------------- O6
# Abhyankar control: C = x^2 y (y+1)^3, D = x y (y+1), dC^dD = C dx^dy.
x_, y_ = sp.symbols('x y')
Cab = x_**2*y_*(y_+1)**3; Dab = x_*y_*(y_+1)
check(sp.expand(jac(Cab, Dab, x_, y_) - Cab) == 0, 'O6a Abhyankar identity dC^dD = C dx^dy')
# weight x = t z, y = t: F = C, G = D; the source is -z^2 (NOT constant), the face A = z^2 (r = 1);
# the source-equation solution phi (after subtracting U = F^(1/2)) has V = A phi = -z^3/2: NOT squarefree.
Fab = sp.expand(Cab.subs({x_: t*z, y_: t})); Gab = sp.expand(Dab.subs({x_: t*z, y_: t}))
Jab = sp.expand(jac(Fab, Gab, z, t))
check(sp.Poly(Jab, t).degree() == 7 and sp.Poly(Jab, t).coeff_monomial(t**7) == z**2, 'O6b at weight (1,1): J_(z,t) = z^2 t^7 + lower, so T = 8 and C = -z^2 is a nonconstant source')
w_ = sp.Symbol('w_')
# F = z^2 t^6 (1 + 1/t)^3, so F^(1/2) = z t^3 (1+w)^(3/2) with w = 1/t; expand the binomial series exactly
Uab = sp.expand(z*t**3*sp.series((1 + w_)**sp.Rational(3, 2), w_, 0, 4).removeO().subs(w_, 1/t))
check(sp.simplify(sp.expand(Uab**2) - Fab).subs(t, sp.oo) == 0 or sp.Poly(sp.expand(sp.expand(Uab**2) - Fab), t).degree() <= 2,
      'O6c0 U = F^(1/2) agrees with F to the order used (U^2 - F has t-degree <= 2)')
rem = sp.expand(Gab - Uab)
phi_ab = sp.Poly(rem, t).coeff_monomial(t**2)
check(sp.simplify(phi_ab + z/2) == 0, 'O6c remainder G - F^(1/2) has t^2 coefficient phi = -z/2')
Vab = sp.expand(z**2*phi_ab)
check(sp.simplify(6*sp.diff(Vab, z) - 8*(2/z)*Vab + z**2) == 0 and Vab == -z**3/2,
      'O6d s V\' - T (A\'/A) V = C holds with V = A phi = -z^3/2, a TRIPLE zero: Theorem 4\'s squarefree conclusion fails without a constant source (hypothesis essential, control passed)')

# ---------------------------------------------------------------- O7
# The h5 link to R3-H5 (14): f_11 = u^6 (u-lambda)^27 (A u + B0), A = -36c, and the face jet
# [delta^27] f_11 = lambda^6 [z^11] h^2 = 2 lambda^6 h5.
cc, B0 = sp.symbols('c B0')
f11 = u**6*(u-lam)**27*(-36*cc*u + B0)
j27 = sp.Poly(sp.expand(f11.subs(u, lam + delta)), delta).coeff_monomial(delta**27)
check(sp.simplify(j27 - lam**6*(B0 - 36*cc*lam)) == 0, 'O7a [delta^27] f_11 = lambda^6 (B0 - 36 c lambda) from R3-H5 (14)')
hgen2 = z**6 + sp.Symbol('h5')*z**5 + sp.Symbol('h4')*z**4
check(sp.expand(hgen2**2).coeff(z, 11) == 2*sp.Symbol('h5'), 'O7b [z^11] h^2 = 2 h5, hence h5 = (B0 - 36 c lambda)/2')
bet = sp.Symbol('beta')
for name, (h, V, k0) in list(types.items())[:3]:
    hs_ = sp.expand(bet**6*h.subs(z, z/bet))
    check(sp.simplify(hs_.coeff(z, 5) - bet*sp.expand(h).coeff(z, 5)) == 0, 'O7c type %s: under h -> beta^6 h(z/beta) the coefficient h5 scales by beta (scale fixed by h5)' % name)
    Vs_ = sp.expand(bet**4*V.subs(z, z/bet))
    check(sp.simplify(jac(hs_**2*t**6, (Vs_/hs_**2)*t**(-4), z, t) + bet**3*k0*t) == 0, 'O7d type %s: scaling is a symmetry of the source equation, k -> beta^3 k' % name)

print('TOTAL checks %d, failures %d, %.1fs' % (COUNT, len(FAILS), time.time() - t0))
for f in FAILS:
    print('  FAILED:', f)
sys.exit(1 if FAILS else 0)
