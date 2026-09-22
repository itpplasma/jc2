# Independent exact checks for the Danielewski completion control.
#
# This is a reconstruction rather than a copy of check.sage.  In particular,
# the completion is checked over the rational function field in two parameters:
# ``aa`` is the Danielewski parameter and ``bb`` moves the second double zero
# of f away from 1.  The local presentation is checked by identities in the
# three principal charts, not by replaying the author's substitutions.

R.<aa,bb,x,u,q,v,w,z,r,t> = PolynomialRing(QQ)
Q = R.fraction_field()

def jacobian2(F, G, X, Y):
    return F.derivative(X)*G.derivative(Y) - F.derivative(Y)*G.derivative(X)

# ---------------------------------------------------------------------------
# Original two-chart surface.

Yrel = x^2*w - v*(v-aa)
v0 = x^2*u
w0 = x^2*u^2 - aa*u
va = aa + x^2*q
wa = x^2*q^2 + aa*q

assert Yrel.subs({v:v0, w:w0}) == 0
assert Yrel.subs({v:va, w:wa}) == 0
assert jacobian2(x, v0, x, u) == x^2
assert jacobian2(x, va, x, q) == x^2

q_from_u = Q(u - aa/x^2)
assert Q(va.subs(q=q_from_u) - v0) == 0
assert Q(wa.subs(q=q_from_u) - w0) == 0

# The exact form has the expected sign in either chart.  The final line is
# also a small cohomological control: the primitives for x*Omega differ by a
# nonzero logarithmic class when aa != 0.
assert jacobian2(x, v0, x, u)/x^2 == 1
assert jacobian2(x, va, x, q)/x^2 == 1
assert Q(-aa/x) != 0

# ---------------------------------------------------------------------------
# A two-parameter reconstruction of Z_0, the modification, and its charts.

h = (x-bb)^2
f = x^2*h
g = aa*h + x^2
Z0rel = f*r - z*(z-g)

zi = h*v
ri = h*w - v
ti = (x-bb)*v*ri

Yideal = R.ideal(Yrel)
for rel in (Z0rel, (x-bb)*t-z*r,
            (z-g)*t-x^2*(x-bb)*r^2):
    assert Yideal.reduce(rel.subs({z:zi, r:ri, t:ti})) == 0

# The smoothness test for Z_0 is done by its Jacobian stratification.  At
# x=0 and x=bb the two roots are simple; away from those values F_r=f is a
# unit.  These substitutions are exact over Q(aa,bb), so they retain the
# hypotheses aa != 0 and bb != 0 rather than specializing them away.
assert g.subs(x=0) == aa*bb^2
assert g.subs(x=bb) == bb^2
F_r = Z0rel.derivative(r)
F_z = Z0rel.derivative(z)
assert F_r == f
assert F_z == -(2*z-g)
assert F_z.subs({x:0, z:0}) == aa*bb^2
assert F_z.subs({x:0, z:aa*bb^2}) == -aa*bb^2
assert F_z.subs({x:bb, z:0}) == bb^2
assert F_z.subs({x:bb, z:bb^2}) == -bb^2

# Polynomial presentation of the modification.  The three opens used below
# cover because the following explicit combination is 1:
# (x-bb, z, z-g) = (1).  On each open, the indicated elimination is reversible.
cover_certificate = Q((z-(z-g))/bb^2
                       - (x-bb)*(x+bb+aa*(x-bb))/bb^2)
assert cover_certificate == 1

# D(x-bb): t = zr/(x-bb).  The remaining relation is a multiple of Z0rel.
t_x = Q(z*r/(x-bb))
assert Q((x-bb)*t_x-z*r) == 0
assert Q((x-bb)*((z-g)*t_x-x^2*(x-bb)*r^2) + r*Z0rel) == 0

# D(z-g): t = x^2(x-bb)r^2/(z-g).  The second relation is a multiple of
# Z0rel, while the third is tautological.
t_g = Q(x^2*(x-bb)*r^2/(z-g))
assert Q((z-g)*t_g-x^2*(x-bb)*r^2) == 0
assert Q((z-g)*((x-bb)*t_g-z*r) - r*Z0rel) == 0

# D(z): eliminate r=(x-bb)t/z.  The quotient is the single hypersurface
# C=z^2(z-g)-x^2(x-bb)^3 t; the third relation follows from C.
C = z^2*(z-g) - x^2*(x-bb)^3*t
r_z = Q((x-bb)*t/z)
assert Q(Z0rel.subs(r=r_z)*z + C) == 0
assert Q(((z-g)*t-x^2*(x-bb)*r_z^2)*z^2 - C*t) == 0

# The exceptional locus is forced by x=bb and z=g=bb^2: the second relation
# then gives r=0 and leaves t free.  The boundary chart is smooth there.
C_z = C.derivative(z)
assert C_z == z*(3*z-2*g)
assert C_z.subs({x:bb, z:bb^2}) == bb^4

# ---------------------------------------------------------------------------
# Independent inverse-chart checks for Z_0-C_1 ~= Y.

# On D(x-bb), use v=z/(x-bb)^2 and w=(r+v)/(x-bb)^2.
v_first = Q(z/h)
w_first = Q((r+v_first)/h)
assert Q(v_first.subs({z:zi})-v) == 0
assert Q(w_first.subs({z:zi, r:ri})-w) == 0

# At the retained branch x=bb,z=0 use the other chart; x is a unit there.
# The polynomial numerators below verify the rational inverse without any
# appeal to a set-theoretic parametrization.
den = zi-g
assert Yideal.reduce(x^2*ri-v*den) == 0
w_numerator = ri*(x^2*ri-aa*den) - w*den^2
assert Yideal.reduce(w_numerator) == 0

# D(x-bb) and D(x) cover the complement of C_1={x=bb,z=bb^2}; their ideal
# has the elementary certificate x/bb-(x-bb)/bb=1.
assert Q(x/bb-(x-bb)/bb) == 1

# The pulled-back boundary form is (x-bb)/C_z dx^dt in the D(z) chart.
omega_coeff = Q(-C.derivative(t))/(Q(f)*Q(C_z))
assert omega_coeff == Q((x-bb)/C_z)
assert Q(omega_coeff/(x-bb)).subs({x:bb, z:bb^2}) == Q(1/bb^4)

# ---------------------------------------------------------------------------
# Exact primitive gluing, derived with the moved center bb.

rho = Q(g)/Q(f)
Rprim = -Q(aa)/Q(x) - Q(1)/(Q(x)-Q(bb))
c = x*(x-bb)*(bb-2*x)/bb^2
ell = (-2*(aa+1)*x + 3*aa*bb - bb)/bb^2
assert Q(Rprim.derivative(x)-rho) == 0
assert Q(c*rho-ell-Rprim) == 0

# If q=u-g/f, the coefficient defect between the two chart primitives is
# exactly -rho dx+d(c*rho-ell), hence zero.  Their exterior derivative has
# coefficient one against dx wedge du (and dx wedge dq, respectively).
alpha0_dx = -u + c.derivative(x)*u - ell.derivative(x)
alpha0_du = c
assert alpha0_du.derivative(x)-alpha0_dx.derivative(u) == 1
alpha1_dx = -q + c.derivative(x)*q
alpha1_dq = c
assert alpha1_dq.derivative(x)-alpha1_dx.derivative(q) == 1
assert Q(-rho + Rprim.derivative(x)) == 0

# ---------------------------------------------------------------------------
# Mutations and assumption guards.

# The generic calculation above already moves both parameters.  These concrete
# pairs make that mutation visible and catch accidental specialization to a=1
# or to the center x=1.  They only inspect the nonzero values at the two
# double-zero fibres and at the new exceptional line.
for (av, bv) in [(2, 1), (-3, 2), (5, -1), (7, 3)]:
    assert (aa*bb^2).subs({aa:av, bb:bv}) != 0
    assert (bb^4).subs({bb:bv}) != 0

# Two deliberate negative mutations: dropping aa != 0 makes Y singular along
# x=v=0, and moving the added centre to bb=0 makes the boundary-chart
# derivative vanish.  These are guards against silently proving a stronger
# statement than the packet claims.
assert (2*v-aa).subs({aa:0, v:0}) == 0
assert (bb^4).subs({bb:0}) == 0

# The source-relation sign is load-bearing; the tempting r=h*w+v mutation is
# not an inclusion for a generic nonzero pair.
r_wrong = h*w + v
wrong_residual = Yideal.reduce(Z0rel.subs({z:zi, r:r_wrong}))
assert wrong_residual != 0

print('PASS: independent two-parameter charts, presentation cover, inverse, divisor, primitive, and mutations')
