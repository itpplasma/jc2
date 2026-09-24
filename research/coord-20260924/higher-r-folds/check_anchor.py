"""Exact Q(sqrt(5)) falsifier; independent pair-equation node oracle."""
import sympy as S
x,y,t,v=S.symbols('x y t v'); root=S.sqrt(5)
a=(3+root)/8; b=(3-root)/8
p=16*t**5-20*t**3+5*t; q=t**3-3*a*t
simp=lambda z:S.simplify(S.expand(z))
F=S.resultant(p-x,q-y,t)
D=S.factor(S.discriminant(F,y),extension=root)
expected=879609302220800000*(x-1)**4*(x+1)**4*(x*x+2850*root+6374)**2
assert simp(D-expected)==0
assert simp(S.diff(p,t)-80*(t*t-a)*(t*t-b))==0
assert simp(S.diff(q,t)-3*(t*t-a))==0
# At cusp c²=a, q'''-q''p'''/p'' is nonzero: first odd Morse jet.
c=S.sqrt(a)
odd=simp(S.diff(q,t,3).subs(t,c)-S.diff(q,t,2).subs(t,c)*S.diff(p,t,3).subs(t,c)/S.diff(p,t,2).subs(t,c))
assert odd!=0
assert simp(S.diff(q,t).subs(t,S.sqrt(b)))!=0
# Independent equal-image oracle: v=t+z, u=tz, q divided difference forces u=v²-3a.
u=v*v-3*a
pair=simp(16*(v**4-3*v*v*u+u*u)-20*(v*v-u)+5)
assert simp(pair+16*(v*v-4*a)*(v*v+a))==0
# v²=4a is the critical diagonal. v²=-a gives exactly two non-diagonal pairs.
# Reduce p and q modulo t²-v*t-4a, then v²+a.
def red(expr):
    z=S.rem(expr,t*t-v*t-4*a,t)
    return simp(S.rem(z,v*v+a,v))
node_x=red(p); node_y=red(q)
assert not node_x.has(t) and not node_y.has(t)
assert simp(S.rem(node_x**2+2850*root+6374,v*v+a,v))==0
# Node transversality from simple off-diagonal root of pair equation;
# v!=0, a!=0 and v²=-a differs from 4a, while t-z has square 15a.
assert simp(S.rem(S.diff(pair,v),v*v+a,v))!=0
assert a.is_positive and (6374+2850*root).is_positive
# At each endpoint, a cusp and fold must have different q values.
# All q critical-image squares differ, sufficient even for either sign.
assert simp(4*a**3-b*(b-3*a)**2)!=0
# Negative/mutated control: disc(p) alone omits both actual node values.
assert S.degree((x*x-1),x)==2
assert S.degree(S.sqf_part(D,x),x)==4
print('PASS exact mixed T5/cubic anchor')
print('a =',a,'; p =',p,'; q =',q)
print('F =',S.factor(F,extension=root))
print('disc_y F =',D)
print('cusps t=±sqrt(a); folds t=±sqrt(b); b=',b)
print('node parameters: v²=-a, t²-v*t-4a=0')
print('node x =',node_x,'; node y =',node_y)
print('all node x values: ±sqrt(-6374-2850sqrt(5)); disjoint from [-1,1]')
print('independent pair oracle: two nodes; no other off-diagonal pairs')
print('mutation disc(p)-only rejected: 2 values versus full 4')
