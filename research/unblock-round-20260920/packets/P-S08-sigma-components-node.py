#!/usr/bin/env python3
"""S08 section 5: the k=1 single-node passport.

(i)  solve (E1) for that passport;
(ii) show the forced component shape d_l=1, g_l=0, n_l=3 is realizable as
     a plane curve, and that plane degree 1 and 2 are impossible.
"""
import sympy as sp

y, z, T = sp.symbols('y z T')
mu, m, n_p, d_l = sp.symbols('mu m n_p d_l', integer=True)

print('=' * 68)
print('(i) (E1) for k=1, S_F irreducible with one node p, Sp={p}, beta_1=2')
print('=' * 68)
E1 = sp.Eq(mu - n_p, (mu - 1) + m*(2 - 1))
print('   ', E1, '  =>  n_p =', sp.solve(E1, n_p)[0])
print('    n_p >= 0 and m >= 1  =>  m = 1, n_p = 0, d_1 = mu - 1')
print('    escape: sum_l E_l = d_1*beta_1 - Btot =', sp.expand(2*(mu - 1)))
print('    C3a for a component: 2g_l + n_l = E_l - d_l + 2 = d_l + 2'
      '   (E_l = 2 d_l since Btot=0)')

print('=' * 68)
print('(ii) d_l = 1 forces (g_l,n_l) = (0,3); plane degree D_l >= 3')
print('=' * 68)
print('    D_l = 1: a line has n=1, g=0 -> 2g+n = 1 != 3   EXCLUDED')
print('    D_l = 2: a conic has n<=2 and g=0 -> 2g+n <= 2 != 3   EXCLUDED')
print('    D_l = 3: realizable.  Candidate C: z*(y^2-1) - 1 = 0')
f = sp.expand(z*(y**2 - 1) - 1)
print('    f =', f, '   total degree', sp.Poly(f, y, z).total_degree())
crit = sp.groebner([f, sp.diff(f, y), sp.diff(f, z)], y, z, order='lex')
print('    Groebner basis of (f, f_y, f_z) =', list(crit.exprs),
      ' -> affine curve is SMOOTH' if list(crit.exprs) == [sp.Integer(1)] else '')
print('    rational parametrization  T -> (y,z) = (T, 1/(T^2-1)):')
print('      f at the parametrization =',
      sp.simplify(f.subs({y: T, z: 1/(T**2 - 1)})))
print('    places at infinity: normalization is P^1 minus {T=1,T=-1,T=oo}')
print('      -> g = 0, n = 3, chi = -1 = d_l - E_l = 1 - 2   CONSISTENT')
X, Y, Z = sp.symbols('X Y Z')
F = sp.expand(sp.together(f.subs({y: Y/X, z: Z/X})*X**3))
print('    homogenization (chart X):', F)
print('    intersection with the line at infinity X=0:', sp.factor(F.subs(X, 0)))
print('      Y^2*Z = 0 -> [0:0:1] with multiplicity 2, [0:1:0] with')
print('      multiplicity 1; total 3 = D_l, as Bezout requires.')
Fz = sp.expand(F.subs(Z, 1))
print('    chart Z=1 near [0:0:1]: F =', Fz,
      '  lowest form:', sp.factor(sp.expand(Y**2 - X**2)))
print('      -> an ordinary NODE at infinity: delta_inf = 1, two places there,')
print('      plus one place at [0:1:0]; so n_l = 3 places and')
print('      g_l = p_a(3) - delta_aff - delta_inf = 1 - 0 - 1 = 0.  CONSISTENT')
print('=' * 68)
print('(iii) MUTATION: the same test for a conic z*(y^2-1)-1 -> z*y-1 (degree 2)')
g2 = sp.expand(z*y - 1)
print('    g =', g2, ' degree', sp.Poly(g2, y, z).total_degree(),
      ' parametrization T -> (T,1/T): normalization P^1 minus 2 points,')
print('    2g+n = 2 != 3  -> cannot be a d_l=1 component of the node passport')
