import sympy as s
x,y,z,B,H,r,q=s.symbols('x y z B H r q')
h=1+x*y
A=h**3*z+y*y*h*(4+3*x*y)
b=y+3*x*h*h*z+3*x*y*y*(4+3*x*y)
c=2*x-3*x*x*y-x**3*z
F=c-b*b
assert s.expand(s.Matrix([A,b,c]).jacobian([x,y,z]).det())==-2
for p in [(0,0,-s.Rational(1,4)),(1,-s.Rational(3,2),s.Rational(13,2)),(-1,s.Rational(3,2),s.Rational(13,2))]:
    assert tuple(s.expand(v).subs(dict(zip((x,y,z),p))) for v in (A,b,c))==(-s.Rational(1,4),0,0)
chart={y:(H-1)/x,z:(5-3*H-B*B/x)/x**2}
G=3*B*B*H*H+B*x*x-4*x*H-2*x
assert s.factor((b.subs(chart)-B)*x*x)==-G
assert s.factor(c.subs(chart))==B*B
assert s.expand(s.discriminant(G,H)-4*x*(4*x-3*B**3*x+6*B**2))==0
assert s.expand(G.subs({x:r*r,B:r*q})/r**2)==3*q*q*H*H+r**3*q-4*H-2
assert s.expand(F.subs(x,0))==-y*y
assert s.expand(b.subs({x:0,y:0}))==0
assert s.expand(s.diff(F,x).subs({x:0,y:0}))==2
# Raw cover singular at every boundary point: its two rows coincide up to sign.
raw=s.Matrix([F,r*r-x]).jacobian([x,y,z,r]).subs({x:0,y:0,r:0})
assert raw.rank()==1
# Mutated chart is detected independently by direct substitution in original b.
wrong={y:(H-1)/x,z:(4-3*H-B*B/x)/x**2}
assert s.factor((b.subs(wrong)-B)*x*x+G)!=0
# Boundary is two reduced lines after adding q: exact ideal at r=0.
K=2-3*x*y-x*x*z
boundary=s.groebner([F,x,b,q*q-K],x,y,q,z)
assert set(boundary.polys[i].as_expr() for i in range(len(boundary.polys)))=={x,y,q*q-2}
print('PASS: original Jacobian, 3 collisions, chart inverse, discriminant, lifted chart, boundary ideal, naive-cover singularity, mutation control')
