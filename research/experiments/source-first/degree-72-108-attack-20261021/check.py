"""Exact, bounded source-interface controls; NOT a replay of Helali's certificates."""
from pathlib import Path
from fractions import Fraction
import json
import sympy as s

HERE = Path(__file__).resolve().parent
checks = []

def check(name, condition):
    assert condition, name
    checks.append(name)

def inside(point, vertices):
    # The listed polygons are counterclockwise; boundaries are included.
    i, j = point
    return all((b[0]-a[0])*(j-a[1])-(b[1]-a[1])*(i-a[0]) >= 0
               for a, b in zip(vertices, vertices[1:]+vertices[:1]))

def lattice(vertices):
    return {(i,j) for i in range(max(a for a,b in vertices)+1)
            for j in range(max(b for a,b in vertices)+1) if inside((i,j), vertices)}

P2 = [(0,0),(1,0),(8,14),(8,16)]
Q2 = [(0,0),(2,1),(12,21),(12,24)]
P1, Q1 = P2+[(0,8)], Q2+[(0,12)]
counts = [len(lattice(v)) for v in (P1,Q1,P2,Q2)]
check('positive: exact polygon support counts', counts == [61,125,25,47])
check('negative: (0,8) is not a smaller-P support', (0,8) not in lattice(P2))
mutant = P2[:-1]+[(8,15)]
check('mutated vertex changes support', lattice(mutant) != lattice(P2))
for label, polygon in [('P1',P1),('Q1',Q1),('P2',P2),('Q2',Q2)]:
    # t=x*y^2,z=1/y sends exponent (i,j) to (i,2*i-j).
    for i,j in lattice(polygon):
        k = 2*i-j
        check(f'{label}: exponent inverse ({i},{j})', (i,2*i-k)==(i,j))

x,y,r,q = s.symbols('x y r q')
def jac(P,Q):
    return s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))
t,z = x*y**2, 1/y
check('positive: Laurent coordinate bracket', jac(t,z)==-1)
check('positive: transformed right hand side', s.cancel(t**2*z**4-x**2)==0)
check('negative: Laurent chart is not a polynomial source automorphism',
      s.denom(s.cancel(z))==y)
check('mutation: wrong z exponent rejected', jac(t,y**-2)!=-1)
check('normalization torus exponent determinant',
      s.Matrix([[1,1,0],[1,8,14],[1,8,16]]).det()==14)

# These test the lawful polynomial transport mechanism, not missing-prime claims.
for m,k in [(2,2),(2,3),(3,2)]:
    P=x+y**m
    Q=y+P**k
    gy=q-r**k
    gx=r-gy**m
    check(f'automorphism ({m},{k}): same constant Jacobian', jac(P,Q)==1)
    check(f'automorphism ({m},{k}): left inverse x',
          s.expand(gx.subs({r:P,q:Q}, simultaneous=True)-x)==0)
    check(f'automorphism ({m},{k}): left inverse y',
          s.expand(gy.subs({r:P,q:Q}, simultaneous=True)-y)==0)
    check(f'automorphism ({m},{k}): right inverse P',
          s.expand(P.subs({x:gx,y:gy}, simultaneous=True)-r)==0)
    check(f'automorphism ({m},{k}): right inverse Q',
          s.expand(Q.subs({x:gx,y:gy}, simultaneous=True)-q)==0)
check('non-Keller negative control rejected', jac(x**2,y)==2*x)

report = {'status':'VERIFIED', 'checks_passed':len(checks),
          'polygon_lattice_counts':counts,
          'scope':'Exact elementary interface controls only; no external certificate replay.',
          'checks':checks}
(HERE/'check-output.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='checks'},indent=2))
