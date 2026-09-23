"""Independent ambient critical-ideal oracle; exact QQ, lex (z,x,w)."""
import sympy as s

x, z, w = s.symbols('x z w')
G = z*z - 1 - 4*x*x*w
F = 1 + w*w/s.Integer(2) + z*(w+w*w/s.Integer(2)) + 2*x*w*w

def critical_basis(f):
    variables = (x,z,w)
    minors = [s.diff(G,variables[i])*s.diff(f,variables[j])
              -s.diff(G,variables[j])*s.diff(f,variables[i])
              for i in range(3) for j in range(i+1,3)]
    return s.groebner([G]+minors,z,x,w,domain=s.QQ)

for name, f, expected in [('asymmetric control',F,True),
                          ('positive w',w,True),
                          ('negative w squared',w*w,False),
                          ('set x coefficient to zero',F-2*x*w*w,False),
                          ('remove odd coupling',1+w*w/s.Integer(2)+2*x*w*w,False)]:
    basis = critical_basis(f)
    unit = len(basis.polys)==1 and basis.polys[0].as_expr()==1
    assert unit == expected, (name,basis)
    print(name, 'UNIT' if unit else 'PROPER')
print('retained restrictions:', [s.expand(F.subs({x:0,z:e})) for e in (1,-1)])
mutant = F-2*x*w*w
p = {x:0,z:1,w:-s.Rational(1,2)}
assert G.subs(p)==0
assert all((s.diff(G,a)*s.diff(mutant,b)-s.diff(G,b)*s.diff(mutant,a)).subs(p)==0
           for a,b in [(x,z),(x,w),(z,w)])
print('coefficient mutation critical point:',p)
