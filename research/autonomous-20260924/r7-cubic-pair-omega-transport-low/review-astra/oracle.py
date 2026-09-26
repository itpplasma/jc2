import sympy as s
import hashlib,json,pathlib
p=pathlib.Path(__file__).resolve().parent.parent
for tag in ('omega','composition'):
 m=json.loads((p/(tag+'-freeze.json')).read_text())
 assert hashlib.sha256((p/(tag+'.patch')).read_bytes()).hexdigest()==m['patch_sha256']
 for f,h in m['files'].items(): assert hashlib.sha256((p/f).read_bytes()).hexdigest()==h
 print(tag,'hashes PASS; manifest base',m['base'])
x,y,u,v,b,e=s.symbols('x y u v b e')
f=y*y-x*(x+1)**2
g=(y-e)**2-(x-b)*(x+1+b/2)**2
J=s.det(s.Matrix([[s.diff(f,x),s.diff(f,y)],[s.diff(g,x),s.diff(g,y)]]))
# Behavioral oracle: actual plane intersection ideal and tangent determinant,
# independent of the normalization discriminant identity in check.py.
for bb,ee in [(s.Rational(1,3),s.Rational(2,5)),(0,2),(-1,2),(-2,2)]:
 ff=g.subs({b:bb,e:ee}); jj=J.subs({b:bb,e:ee})
 G=s.groebner([f,ff,jj],y,x)
 assert list(G)==[1],(bb,ee,G)
 # two free own nodes: neither belongs to the other curve
 assert ff.subs({x:-1,y:0})!=0
 assert f.subs({x:-1-bb/2,y:ee})!=0
 print('plane Jacobian singular-intersection ideal is unit',bb,ee)
# Mutation: deleting Delta restrictions admits the A4 node-tangency point.
bb=-s.Rational(8,9);ee=4*s.I/27
G=s.groebner([f,g.subs({b:bb,e:ee}),J.subs({b:bb,e:ee})],y,x,extension=s.I)
assert list(G)!=[1]
assert all(s.simplify(z.subs({x:-1,y:0}))==0 for z in G)
print('guard-deletion mutation rejected at exact A4 point')
# Derive infinity jets from implicit equations, not proposed coefficients.
for expr in [v-u*(u+v)**2,v*(1-e*v)**2-(u-b*v)*(u+(1+b/2)*v)**2]:
 jet=0
 for n in range(1,8):
  c=s.Symbol('c');trial=jet+c*u**n
  coeff=s.expand(expr.subs(v,trial)).coeff(u,n)
  jet+=s.solve(coeff,c)[0]*u**n
 print('derived infinity jet:',s.expand(jet))
 if expr==v-u*(u+v)**2: first=jet
 else: assert s.expand(jet-first).coeff(u,6)==2*e
# e=0 loses order-six contact; explicit generic deck point has order seven.
assert s.expand((jet-first).subs({e:0,b:2})).coeff(u,7)==-5
print('e-guard mutation rejected: infinity contact becomes seven at (2,0)')
print('PASS')
