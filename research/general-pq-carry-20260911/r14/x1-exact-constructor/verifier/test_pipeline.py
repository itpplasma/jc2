"""Focused, reproducible exact calibration; no project gate/promotion implied."""
import hashlib
import json
from pathlib import Path
import platform
import sys
import time
import sympy as s
BASE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(BASE))
from compiler.native import Chart,RawSystem,rectangle,triangle,jacobian,laurent_coefficients,x,y,z,t
from compiler.response import toeplitz,H,capped_coordinates,reconstruct_defect,cap_equations,rational_pivot_transport,resonance_list
from verifier.primary import verify as primary
from verifier.independent import verify as independent

checks=0

def check(statement):
    global checks
    if not statement:
        raise AssertionError(f'Exact check {checks+1} failed')
    checks+=1


def encode(expr,T):
    rows=[]
    for (i,j),c in s.Poly(s.expand(expr),x,y).terms():
        polynomial=s.Poly(c,T)
        rows.append([i,j,[str(polynomial.nth(k)) for k in range(polynomial.degree()+1)]])
    return rows

start=time.perf_counter()
charts=[Chart(t**8,6,1),Chart(1+t**12,7,2)]
for n,k in [(2,2),(3,2),(4,3)]:
    P=x+y**n; Q=y+P**k
    for chart in charts:
        for F in [P,Q]:
            pulled=chart.pullback(F)
            native,residual=chart.inverse_image(pulled)
            check(not residual and s.expand(native-F)==0)
            check(s.expand(chart.pullback(native)-pulled)==0)
    check(jacobian(P,Q)==1)
# Complete high-centre coefficient cancellation (cannot drop the low chart row).
chart=Chart(t**12,7,2)
check(s.expand(chart.pullback(x*x*y**6)-(t**12+2*z*t**7+z*z*t*t))==0)
check(chart.inverse_image(chart.pullback(x*x*y**6))[0]==x*x*y**6)
# NC3c: native y^-6 has unit coefficient, despite constant rational Jacobian.
chart=Chart(t**8,6,1)
F=t*t*(z*z+1); G=t**3*(z**3+s.Rational(3,2)*z)
P,forbidden=chart.inverse_image(F)
check(any(r['x_power']==0 and r['t_power']==6 and r['coefficient']==1 for r in forbidden))
u=x*y**5-y**-3
check(jacobian(u*u+y**-2,u**3+s.Rational(3,2)*u*y**-2)==3)
try:
    chart.pullback(u*u+y**-2)
except s.PolynomialError:
    check(True)
else:
    check(False)
# Deck and support exclusions, not just positive t powers.
check(bool(Chart(0,7,2).inverse_image(t**-1)[1]))
check(bool(Chart(0,7,2).inverse_image(z*t**7,[(0,0)])[1]))
# Capped response with arbitrary, non-squarefree B: Thm 9 itself needs no Bezout.
b0,b1,b2,b3=s.symbols('b0 b1 b2 b3')
B=z**4+b3*z**3+b2*z*z+b1*z+b0
for theta in map(s.Rational,[0,1,2,3,4]):
    P,W=toeplitz(B,theta)
    check((P*W-s.eye(3)).applyfunc(s.expand)==s.zeros(3))
    matrix=s.Matrix(3,3,lambda i,k:s.Poly(H(B,theta,z**(k+1)),z).nth(i))
    check((matrix*P-P*s.diag(*[k-theta for k in range(1,4)])).applyfunc(s.expand)==s.zeros(3))
B=-s.Rational(3,4)*z*z-1
I=s.invert(s.diff(B,z),B,z)
e=s.Symbol('e0')+s.Symbol('e1')*z+s.Symbol('e2')*z*z+s.Symbol('e3')*z**3
q,u=capped_coordinates(B,e,I)
check(s.expand(reconstruct_defect(B,q,u)-e)==0)
check(set(cap_equations(reconstruct_defect(B,q,u),1))=={s.Symbol('e2'),s.Symbol('e3')})
check(resonance_list(6,5,2,12)==[(2,1)])
a,c,r=s.symbols('a c r')
generators=[2*a+c,a*a+r,a-r]  # includes nonlinear cap/image equations
transport,graph=rational_pivot_transport(generators,[(a,2,c)])
check(transport==[0,c*c/4+r,-c/2-r])
try:
    rational_pivot_transport(generators,[(a,c,0)])
except ValueError:
    check(True)
else:
    check(False)
# Independently written evaluators agree over a genuinely algebraic field.
T=s.Symbol('T')
P=x+T*y*y;Q=y+P*P
q=y-x*x;g=x-T*q*q
record={'name':'Q(sqrt(2)) automorphism calibration; NOT a counterexample',
        'field':{'minimal_polynomial_ascending':['-2','0','1'],
                 'embedding':'either complex root; all identities hold in the number field'},
        'P':encode(P,T),'Q':encode(Q,T),'inverse':[encode(g,T),encode(q,T)]}
(BASE/'verifier'/'algebraic-automorphism.json').write_text(json.dumps(record,indent=2)+'\n')
for verify in [primary,independent]:
    verdict=verify(record)
    check(verdict['jacobian_one'])
    check(all(verdict['four_inverse_identities']))
    check(not verdict['counterexample_verified'])
check(primary(record)==independent(record))
# A real collision but a failed Keller condition must be rejected.
false={'field':{'minimal_polynomial_ascending':['0','1']},'P':[[2,0,['1']]],'Q':[[0,1,['1']]],
       'collision':{'a':[['1'],['0']],'b':[['-1'],['0']],'u':['1/2'],'v':['0']}}
for verify in [primary,independent]:
    verdict=verify(false)
    check(all(verdict['collision_values']) and verdict['non_diagonal_unit'])
    check(not verdict['jacobian_one'] and not verdict['counterexample_verified'])
# Characteristic-p artifact never accepted as characteristic zero.
false['P']=[[1,0,['1']],[3,0,['-1']]]
check(not primary(false)['jacobian_one'])
check(not independent(false)['jacobian_one'])
# Collision formulation may not falsely exclude ordinary affine automorphisms.
system=RawSystem(rectangle(1,1),rectangle(1,1))
P,Q,pc,qc=system.native_pair()
for row in [(0,0),(1,0),(0,1),(1,1)]:
    sparse=sum(f*pc[i]*qc[j] for i,j,f in system.jacobian_row(row))
    check(s.expand(sparse-s.Poly(jacobian(P,Q),x,y).coeff_monomial(x**row[0]*y**row[1]))==0)
measurements=[]
for name,system in [('corner-8-28-raw',RawSystem(rectangle(16,56),rectangle(24,84),True)),
                    ('degree-72-108-raw',RawSystem(triangle(72),triangle(108),False))]:
    result=system.measure();result['id']=name
    specification=system.specification()
    text=json.dumps(specification,sort_keys=True,separators=(',',':'))
    result['input_sha256']=hashlib.sha256(text.encode()).hexdigest()
    (BASE/'compiler'/f'{name}.json').write_text(json.dumps(specification,indent=2)+'\n')
    measurements.append(result)
report={'result':'PASS','exit_status':0,'checks':checks,'python':platform.python_version(),
        'sympy':s.__version__,'elapsed_seconds':round(time.perf_counter()-start,6),
        'command':'python verifier/test_pipeline.py',
        'scope':'compiler/control calibrations; no witness and no H9/H10/universal exclusion',
        'measurements':measurements,
        'file_sha256':{str(p.relative_to(BASE)):hashlib.sha256(p.read_bytes()).hexdigest()
                       for sub in ['compiler','verifier'] for p in sorted((BASE/sub).glob('*.py'))}}
(BASE/'certificates'/'run-001.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
