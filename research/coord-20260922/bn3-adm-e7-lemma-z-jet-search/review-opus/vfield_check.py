"""D=2x d/dx+3y d/dy equals the regular vector field -z d/dz + 7 s d/ds in the
E7 chart x=L z^-2, y=L z^-3, L=1+z^7 s (tangent to E7={z=0}); checked on random f."""
import sympy as sp, random
random.seed(11)
x, y, z, s = sp.symbols('x y z s')
ch = lambda f: sp.expand(f.subs({x: (1+z**7*s)*z**-2, y: (1+z**7*s)*z**-3}))
ok = True
for _ in range(3):
    f = sum(random.randint(-5, 5)*x**i*y**j for i in range(4) for j in range(4))
    lhs = ch(2*x*sp.diff(f, x)+3*y*sp.diff(f, y)); F = ch(f)
    ok &= sp.expand(lhs - (-z*sp.diff(F, z)+7*s*sp.diff(F, s))) == 0
print("D == -z*d_z + 7*s*d_s in E7 chart:", ok)
