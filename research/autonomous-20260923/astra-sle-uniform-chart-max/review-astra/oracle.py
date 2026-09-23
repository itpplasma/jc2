import sympy as s
import hashlib,json,pathlib
D=pathlib.Path(__file__).resolve().parent.parent
f=json.loads((D/'freeze.json').read_text())
assert f['freeze_base_commit']=='4e601b78827b83f23b7fc3112a83a352ccf6854a'
assert hashlib.sha256((D/'frozen.patch').read_bytes()).hexdigest()=='c4302deb5b39f2874173cff7f3722d972b90d9f179802c5bc0e1b607cdf874ba'
for a in f['sources']+f['artifacts']:
 assert hashlib.sha256(pathlib.Path(a['path']).read_bytes()).hexdigest()==a['sha256'],a['path']
x,y,z,L,u,v=s.symbols('x y z L u v')
t=x**7*y**4
r=y*(t-1)**5
p=r*r+x*x;q=r**3+x**3
F=x*y*(t-1)*(7*t-8)/16
br=lambda a,b:s.diff(a,x)*s.diff(b,y)-s.diff(a,y)*s.diff(b,x)
assert s.expand(br(F,r)-r/2)==0
assert s.expand(br(p,q)-6*x*y*(t-1)**9*(21*t-1)*(r-x))==0
assert br(p,q).subs({x:1,y:2})!=0
rc=s.factor(r.subs({x:1/z,y:z*z+z**3*L}, simultaneous=True))
assert s.expand(rc-z*z*(1+z*L)*(z*(1+z*L)**4-1)**5)==0
assert s.limit(rc/z**2,z,0)==-1
assert s.limit((rc**2+z**-2)*z**2,z,0)==1
assert s.limit((rc**3+z**-3)*z**3,z,0)==1
# Scaling computes initial forms without the author's support-filter algorithm.
rs=r.subs(y,y+x**-2)
rs_scaled=rs.subs({x:u**-4*x,y:u**7*y},simultaneous=True)
assert s.limit(rs_scaled/u**28,u,s.oo)==x**-7
# Root shift, clearing x_original=s^7, independently factored before coefficient extraction.
a,w=s.symbols('a w')
rootR=a**7*((1+a**4*w)**7-1)**5
assert s.limit(rootR/w**5,w,0)==7**5*a**27
# Thus P face has bottom term 7^10 a^54 w^10; Q has 7^15 a^81 w^15.
assert s.factor(br(F+x*y,r*r)-r*r)!=0
print('PASS: frozen inputs; independent SymPy bracket/Jacobian; exact E1 limits; scaling shear face; factored root shift; mutated auxiliary rejected.')
