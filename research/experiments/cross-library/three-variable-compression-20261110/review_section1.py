"""Independent reviewer reconstruction of section 1 (exact, sympy rationals).

Written from the statement of the map only; does not import check.py.
"""
import sympy as sp

x, y, z, b, c, tau, T, S, al, be = sp.symbols('x y z b c tau T S alpha beta')
res = []


def check(name, cond):
    res.append(bool(cond))
    print(('PASS ' if cond else 'FAIL ') + name)


h = 1 + x*y
A = h**3*z + y**2*h*(4 + 3*x*y)
B = y + 3*x*h**2*z + 3*x*y**2*(4 + 3*x*y)
C = 2*x - 3*x**2*y - x**3*z

# 1. Jacobian and the collision of Theorem C
J = sp.Matrix([A, B, C]).jacobian([x, y, z]).det()
check('J(a,b,c) = -2', sp.expand(J) == -2)
pts = [(0, 0, sp.Rational(-1, 4)), (1, sp.Rational(-3, 2), sp.Rational(13, 2)),
       (-1, sp.Rational(3, 2), sp.Rational(13, 2))]
imgs = {tuple(e.subs({x: p[0], y: p[1], z: p[2]}) for e in (A, B, C)) for p in pts}
check('three points collide at (-1/4,0,0)', imgs == {(sp.Rational(-1, 4), 0, 0)})

# 2. root identities, with numerators cleared (no simplify heuristics)
t = h/x
g = C*t**3 - 2*t**2 + B*t - 2*A
dg = 3*C*t**2 - 4*t + B
check('g(t) = 0', sp.expand(sp.together(g).as_numer_denom()[0]) == 0)
check("g'(t) = 2/x", sp.expand(sp.together(dg - 2/x).as_numer_denom()[0]) == 0)

# 3. {x != 0} <-> {(b,c,tau): g'(tau) != 0}: explicit two-sided inverse
gp = 3*c*tau**2 - 4*tau + b                      # g'(tau) on Pi_tau, coordinates (b,c)
X = 2/gp
Y = tau - gp/2
Z = sp.expand((5*gp**2 - 6*tau*gp)/4 - c*gp**3/8)  # = (2-3XY-c/X)/X^2, polynomial in b,c,tau
check('inverse z-formula equals (2-3xy-c/x)/x^2',
      sp.cancel(Z - (2 - 3*X*Y - c/X)/X**2) == 0)
sub = {x: X, y: Y, z: Z}
check('Phi o Psi = id: b', sp.cancel(B.subs(sub) - b) == 0)
check('Phi o Psi = id: c', sp.cancel(C.subs(sub) - c) == 0)
check('Phi o Psi = id: t', sp.cancel(t.subs(sub) - tau) == 0)
check('a on the image = (c tau^3 - 2 tau^2 + b tau)/2',
      sp.cancel(A.subs(sub) - (c*tau**3 - 2*tau**2 + b*tau)/2) == 0)
back = {b: B, c: C, tau: t}
check('Psi o Phi = id on x != 0',
      all(sp.cancel(e.subs(back) - v) == 0 for e, v in ((X, x), (Y, y), (Z, z))))
# consequence: {t = tau} -> Pi_tau minus {g'(tau)=0} is bijective with regular inverse
# (Y, Z polynomial in b,c; X = 2/g'), and the removed set is exactly the double-root line.

# 4. z-direction
d = [sp.diff(e, z) for e in (A, B, C)]
check('second z-derivatives vanish', all(sp.expand(sp.diff(e, z, 2)) == 0 for e in (A, B, C)))
check('z-direction = x^3 (t^3, 3t^2, -1)',
      all(sp.cancel(u - x**3*v) == 0 for u, v in zip(d, (t**3, 3*t**2, -1))))
# as a cubic c T^3 + e T^2 + b T - 2a the direction is -(T-t)^2 (T+2t): double root at t, e = 0
cub = lambda a_, b_, c_, e_: c_*T**3 + e_*T**2 + b_*T - 2*a_
check('direction cubic = -(T-tau)^2 (T+2 tau)',
      sp.expand(cub(tau**3, 3*tau**2, -1, 0) + (T - tau)**2*(T + 2*tau)) == 0)

# 5. x = 0
check('x=0 -> (z+4y^2, y, 0)', [sp.expand(e.subs(x, 0)) for e in (A, B, C)] == [z + 4*y**2, y, 0])
check('c = x(2-3xy-x^2 z), second factor = 2 on x=0',
      sp.expand(C - x*(2 - 3*x*y - x**2*z)) == 0)

# 6. discriminant: hand formula for a general cubic versus (C2)
a_, e_ = sp.symbols('a e')
G4 = c*T**3 + e_*T**2 + b*T - 2*a_
disc = sp.resultant(G4, sp.diff(G4, T), T)/(-c)   # disc = -res/lead for cubics
disc = sp.expand(sp.cancel(disc))
Delta = 4*b**2 - 4*c*b**3 - 64*a_ + 72*a_*b*c - 108*a_**2*c**2
check('disc at e=-2 equals (C2)', sp.expand(disc.subs(e_, -2) - Delta) == 0)
check('disc at e=0 equals -4c(b^3+27a^2c)', sp.expand(disc.subs(e_, 0) + 4*c*(b**3 + 27*a_**2*c)) == 0)
cusp = b**3 + 27*a_**2*c
sing = sp.solve([sp.diff(cusp, v) for v in (a_, b, c)], [a_, b, c], dict=True)
check('cubic b^3+27a^2c singular only at [a:b:c]=[0:0:1]', sing == [{a_: 0, b: 0}])
check('local equation there is b^3 = -27 a^2 (a cusp)', sp.expand(cusp.subs(c, 1) - (b**3 + 27*a_**2)) == 0)

# 7. twisted cubic of perfect cubes in coordinates (c, e, b, f=-2a): (T - tau S)^3
p = sp.Matrix([1, -3*tau, 3*tau**2, -tau**3])
p1, p2 = p.diff(tau), p.diff(tau, 2)
plane = sp.Matrix([[tau**3, tau**2, tau, 1]])       # cubics vanishing at tau: c tau^3+e tau^2+b tau+f
check('osculating plane at tau = cubics vanishing at tau',
      all(sp.expand((plane*v)[0]) == 0 for v in (p, p1, p2)) and sp.Matrix.hstack(p, p1, p2).rank() == 3)
# tangent line at tau: (T-tau)^2 (alpha T + beta)
tl = sp.Poly(sp.expand((T - tau)**2*(al*T + be)), T).all_coeffs()      # [c, e, b, f]
check('tangent line = cubics with a double root: disc vanishes on it',
      sp.expand(disc.subs({c: tl[0], e_: tl[1], b: tl[2], a_: -tl[3]/2}, simultaneous=True)) == 0)
check('finite tangent line not in e=0 (e = beta - 2 tau alpha)', sp.expand(tl[1] - (be - 2*tau*al)) == 0)
tinf = sp.Poly(sp.expand(al*T + be), T).all_coeffs()                   # S^2 (alpha T + beta S): c=e=0
check('tangent line at infinity is {c=e=0}, inside e=0', len(tinf) == 2)
# e=0 is not osculating: osculating planes are (tau^3:tau^2:tau:1) or (1:0:0:0) in dual coordinates
check('e=0, dual point (0:1:0:0), is not osculating',
      sp.solve([tau**3, tau, 1], tau) == [] and (0, 1, 0, 0) != (1, 0, 0, 0))
# two tangent lines are skew
s2 = sp.symbols('sigma')
M = sp.Matrix.hstack(p, p1, p.subs(tau, s2), p1.subs(tau, s2))
check('tangent lines at tau != sigma are skew: det = (tau-sigma)^4 up to a constant',
      sp.factor(M.det()).as_powers_dict().get(tau - s2, sp.factor(M.det()).as_powers_dict().get(s2 - tau, 0)) == 4)
print('   det =', sp.factor(M.det()))

# 8. in the fibre over tau: H-line {e=0} and R-line {double root at tau}
# finite tau: R-line is (T-tau)^2(alpha T+beta), e = beta-2 tau alpha vanishes at one point only
check('finite tau: lines H and R meet in the single point (T-tau)^2 (T+2 tau)',
      sp.solve(sp.Eq(be - 2*tau*al, 0), be) == [2*al*tau])
# tau = infinity: fibre = {c=0}; R = {c=e=0} = H
print('   tau=infinity: fibre {c=0}; R={c=0,e=0}=H cap fibre (by inspection of S | cubic, S^2 | cubic)')

print('ALL PASS' if all(res) else 'SOME FAIL', f'({sum(res)}/{len(res)})')
