"""Exact algebra tests; no source-topology or universal-exclusion claim."""
import math
import sympy as s

a,b=s.symbols('a b')
F=a*b
G=-a*a/2-a*b**3-a*b**5/2+b**6/s.Integer(6)+b**8/s.Integer(4)+b**10/s.Integer(10)
J=s.det(s.Matrix([[s.diff(H,z) for z in (a,b)] for H in (F,G)]))
assert s.expand(J-(a-b**3-b**5)**2)==0
assert s.expand(J-(a-b**3-b**5)**3)!=0 # mutated normal index
rows=0
for e in range(1,10):
 for f in range(1,8):
  for c in range(-3,11):
   for t in range(-4,15):
    C=f*(c-1)+1
    g=math.gcd(e,f*(t-c)+f-1)
    predicted=e*f//g
    # Independent finite torus-cover oracle: iterate the target fibre's
    # endpoint in the two angular coordinates, solving longitude first.
    hits=[]
    for d in range(1,e*f+1):
     if d%f: continue
     lam=-d//f
     normal_numerator=d*t+C*lam
     if normal_numerator%e==0:
      hits.append((d,normal_numerator//e,lam))
    d,x,y=hits[0]
    assert d==predicted
    assert (x,y)==((f*(t-c)+f-1)//g,-e//g)
    assert math.gcd(x,y)==1
    rows+=1
# A concrete case detects the erroneous multiply-the-f1-slope-by-f rule.
e,f,c,t=3,2,8,15
assert min(d for d in range(1,7) if d%f==0 and (d*t-(d//f)*(f*(c-1)+1))%e==0)==2
assert min(d for d in range(1,7) if d%f==0 and (d*t-(d//f)*(f*c))%e==0)==6
print(f'PASS: exact degree-12 Jacobian and mutation; {rows} torus-cover lift rows; f=2 correction mutation rejected.')
