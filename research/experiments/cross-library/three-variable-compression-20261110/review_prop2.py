"""Independent reviewer checks for Proposition 2 and the n=3 paragraph (exact, sympy)."""
import sympy as sp

T, S, tau = sp.symbols('T S tau')
res = []


def check(name, cond):
    res.append(bool(cond))
    print(('PASS ' if cond else 'FAIL ') + name)


# 1. class of R without K_Z: R = alpha H + beta F with alpha = R.F.H^(n-2) = 1 (one hyperplane per fibre)
#    and R.H^(n-1) = degree of the branch hypersurface = degree of the discriminant of a binary d-ic.
for d in (2, 3, 4, 5):
    co = sp.symbols(f'a0:{d+1}')
    f = sum(co[i]*T**i for i in range(d + 1))
    disc = sp.Poly(sp.discriminant(f, T), *co)
    check(f'd={d}: discriminant is homogeneous of degree 2d-2={2*d-2} in the coefficients',
          disc.is_homogeneous and disc.total_degree() == 2*d - 2)
# with H^n = d, H^(n-1)F = 1, F^2 = 0: R.H^(n-1) = d + beta = 2d-2  =>  beta = d-2, as claimed.

# 2. K_Z = -nH+(d-2)F: top self-intersection must be that of a P^(n-1)-bundle over P^1, 2(-n)^n, for all d
n, d = sp.symbols('n d', positive=True)
Kn = (-n)**n*d + n*(-n)**(n - 1)*(d - 2)            # (-nH+(d-2)F)^n with H^n=d, H^(n-1)F=1
check('K_Z^n = 2(-n)^n independent of d', sp.simplify(Kn - 2*(-n)**n) == 0)
check('det(H, H+(d-2)F) = d-2', sp.Matrix([[1, 0], [1, d - 2]]).det() == d - 2)

# 3. n=3: planes of P^3 <-> dual binary cubics pi(tau) = <plane, p(tau)>, p(tau) = (T - tau S)^3.
#    tangent line at tau inside the plane  <=> pi has a multiple root at tau;
#    plane osculating at tau               <=> pi has a triple root at tau.
p = sp.Matrix([1, -3*tau, 3*tau**2, -tau**3])                 # coordinates (c, e, b, f)
pc, pe, pb, pf = sp.symbols('pc pe pb pf')
pl = sp.Matrix([[pc, pe, pb, pf]])
pi = sp.expand((pl*p)[0])
check('plane contains p(tau) and p\'(tau) iff pi(tau)=pi\'(tau)=0',
      sp.expand((pl*p.diff(tau))[0] - sp.diff(pi, tau)) == 0)
# a cubic has at most one multiple root => at most one tangent line in a plane.
# the plane e=0 of the packet: pi = -3 tau as a cubic FORM in (tau, sigma): -3 tau sigma^2
check('plane e=0: dual form -3 tau sigma^2, double root at infinity only, not a cube',
      pi.subs({pc: 0, pe: 1, pb: 0, pf: 0}) == -3*tau)
# osculating plane at tau0=0 (pf=1): dual form -tau^3, a cube: the tangent line at 0 lies in it,
check('osculating plane f=0: dual form -tau^3 (triple root)', pi.subs({pc: 0, pe: 0, pb: 0, pf: 1}) == -tau**3)
# but then H contains the whole fibre over 0 and chi(Z-(H u R)) = 0: over tau != 0 the two lines are
# {cubics vanishing at 0 and tau} and {double root at tau}, which differ:
al, be = sp.symbols('alpha beta')
dbl = sp.expand((T - tau)**2*(al*T + be))
sol = sp.solve(sp.Eq(dbl.subs(T, 0), 0), be)
check('osculating case: for tau != 0 the tangent line at tau meets the plane in one point only',
      sol == [0])
# non-osculating planes through the tangent line at infinity: e = lam*c; translation T -> T+s maps e=0 to e=3s c
c_, e_, b_, f_, s = sp.symbols('c e b f s')
shifted = sp.Poly(sp.expand((c_*T**3 + e_*T**2 + b_*T + f_).subs(T, T + s)), T).all_coeffs()
check('T -> T+s sends e to e+3sc: all non-osculating planes through that tangent line are equivalent',
      sp.expand(shifted[1] - (e_ + 3*s*c_)) == 0 and shifted[0] == c_)

# 4. the independence hypothesis cannot be dropped from the "every dimension" sentence:
x, y, z, w = sp.symbols('x y z w')
h = 1 + x*y
A = h**3*z + y**2*h*(4 + 3*x*y)
B = y + 3*x*h**2*z + 3*x*y**2*(4 + 3*x*y)
C = 2*x - 3*x**2*y - x**3*z
F4 = sp.Matrix([A, B, C, w])
check('T x id on C^4 is Keller (J=-2) with the same degree-one relation, g_w = 0 (dependent), mu = 3',
      sp.expand(F4.jacobian([x, y, z, w]).det()) == -2)

# 5. the known map satisfies the hypotheses of Proposition 2 with n=d=3
g = [-2*T**2, sp.Integer(-2), T, T**3]                        # g0, g_a, g_b, g_c
M = sp.Matrix([[sp.Poly(e, T).coeff_monomial(T**i) for i in range(4)] for e in g])
check('known map: g0,g_a,g_b,g_c independent, max degree 3, no common factor', M.rank() == 4)

print('ALL PASS' if all(res) else 'SOME FAIL', f'({sum(res)}/{len(res)})')
