"""Independent symbolic oracle for geometry, not for the ZvK topology."""
import sympy as S
s,A,B,C,D,E,F=S.symbols('s A B C D E F')
x=A*s**4+B*s**3+C*s*s+D*s+E; y=s*s+F
assert S.expand(x-x.subs(s,-s)-2*s*(B*s*s+D)) == 0
# At the two node preimages, tangent determinant is 8 D s.
det=S.expand(S.diff(x,s)*(-2*s)-S.diff(x,s).subs(s,-s)*(2*s))
assert S.rem(det-8*D*s,B*s*s+D,s)==0
# Infinity characteristic after cancelling quadratic contact.
assert S.Poly(x-A*y*y,s).degree()==3
sample={A:1,B:1,C:0,D:1,E:S.Rational(1,5),F:S.Rational(2,7)}
h=S.expand((x*x-y**3).subs(sample))
assert S.degree(h,s)==8 and S.gcd(h,S.diff(h,s))==1
node=S.rem(h,s*s+1,s)
assert node == S.Rational(15473,8575)
# Negative mutation: D=0 has zero derivative at s=0 (cuspidal branch).
assert S.diff(x,s).subs({D:0,s:0})==0
assert S.diff(y,s).subs(s,0)==0
# Smooth control B=0,D=1: the only possible collision s,-s is s=0.
assert S.factor((x-x.subs(s,-s)).subs({B:0,D:1}))==2*s
print('PASS: node, immersion guard, infinity characteristic, 8 distinct intersections, node avoidance; cusp mutation and smooth control')
print('h =',h)
print('node g =',node)
