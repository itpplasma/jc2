"""Exact degree-72 sparse-P / full-Q coefficient elimination and dual discovery."""
import hashlib
import json
from pathlib import Path
import platform
import sys
import time
import sympy as s
BASE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(BASE))
from compiler.mate import MateSystem
from verifier.dual_independent import verify as verify_dual
from verifier.primary import verify as primary
from verifier.independent import verify as independent
L,M=s.symbols('lambda mu')
start=time.perf_counter()
model=MateSystem({(1,0):1,(16,56):L,(8,20):M},(24,84))
graph,residuals,pivots=model.eliminate()

def encode(expr):
    return [[i,j,str(c)] for (i,j),c in s.Poly(s.expand(expr),L,M).terms() if c!=0]

certs=[]
for name,row,expected in [('lambda-square',(30,112),-s.Rational(384,19)*L**2),
                          ('mu-fourth',(28,80),-s.Rational(34816,2501)*M**4)]:
    weights=model.certificate(row)
    columns,source=model.check_certificate(weights)
    assert not columns and source==expected and residuals[row]==expected
    certs.append({'id':name,'target_scalar':encode(source),
                  'row_weights':[[i,j,encode(c)] for (i,j),c in sorted(weights.items())]})
record={'schema':'r14-x1-parametric-dual-v1','parameters':['lambda','mu'],
        'P':[[i,j,encode(c)] for (i,j),c in sorted(model.p_terms.items())],
        'Q_rectangle':[24,84],
        'equations':'ALL coefficients of J(P,Q)-1; no collision assumptions needed',
        'certificates':certs}
text=json.dumps(record,indent=2)+'\n'
(BASE/'certificates'/'degree72-duals.json').write_text(text)
verdict=verify_dual(record)
assert verdict['result']=='PASS'
# Check every transformed pivot against the ENTIRE row, not just its pivot.
for row in pivots:
    value=sum(c*graph[ij] for ij,c in model.rows[row].items())-int(row==(0,0))
    assert s.expand(value)==0
# Retain zero strata: lambda=mu=0 is precisely the triangular mate family.
for (i,j),value in graph.items():
    expected=s.Symbol(f'c{i}') if j==0 else s.Integer(i==0 and j==1)
    assert value.subs({L:0,M:0})==expected
assert all(value.subs({L:0,M:0})==0 for value in residuals.values())
# Exact algebraic sample of the positive-dimensional zero-parameter component.
# P=x, Q=y+sqrt(2)*x^24 + (1/3)*x^7; collision-free and all four inverse identities.
control={'field':{'minimal_polynomial_ascending':['-2','0','1']},
         'P':[[1,0,['1']]],
         'Q':[[0,1,['1']],[24,0,['0','1']],[7,0,['1/3']]],
         'inverse':[[[1,0,['1']]],[[0,1,['1']],[24,0,['0','-1']],[7,0,['-1/3']]]]}
assert primary(control)==independent(control)
assert all(primary(control)['four_inverse_identities'])
# Additional calibration: P=x+x^2, no Q in a finite full rectangle.
control_system=MateSystem({(1,0):1,(2,0):1},(3,3))
g2,r2,p2=control_system.eliminate()
assert any(value.is_Rational and value!=0 for value in r2.values())
# Persist all graph entries and ALL nonpivot residuals (including zeros).
compiled={'P':'x+lambda*x^16*y^56+mu*x^8*y^20','Q_rectangle':[24,84],
          'free_constants':[f'c{i}' for i in range(25)],
          'graph':[[i,j,str(value)] for (i,j),value in sorted(graph.items())],
          'remaining_jacobian_rows':[[i,j,str(value)] for (i,j),value in sorted(residuals.items())]}
compiled_text=json.dumps(compiled,sort_keys=True,indent=2)+'\n'
(BASE/'compiler'/'degree72-mate-compiled.json').write_text(compiled_text)
variables=[L,M]+list(s.symbols('c0:25'))
nonzero=[value for value in residuals.values() if value!=0]
degrees={}
for value in nonzero:
    degree=int(s.Poly(value,*variables).total_degree())
    degrees[degree]=degrees.get(degree,0)+1
report={'result':'PASS','exit_status':0,'command':'python verifier/test_mate.py',
        'python':platform.python_version(),'sympy':s.__version__,
        'native_P_degrees':{'lambda_nonzero':72,'lambda_zero_mu_nonzero':28,'both_zero':1},
        'native_Q_degree_cap':108,'P_parameters':2,'Q_coefficients':2125,
        'full_jacobian_rows':len(model.rows),'linear_matrix_nonzero_entries':sum(map(len,model.rows.values())),
        'rational_pivots':len(pivots),'retained_Q_constants':25,
        'retained_coefficient_rows':len(residuals),'nonzero_retained_rows':len(nonzero),
        'retained_equation_degree_histogram':degrees,
        'raw_variables_with_collision':2133,'variables_after_pivots_with_collision':33,
        'raw_equations_with_collision':len(model.rows)+3,
        'equations_after_pivots_with_collision':len(residuals)+3,
        'compiled_input_sha256':hashlib.sha256(compiled_text.encode()).hexdigest(),
        'certificate_sha256':hashlib.sha256(text.encode()).hexdigest(),
        'independent_dual_verification':verdict,
        'zero_parameter_component':'Q=y+sum_(i=0)^24 c_i*x^i; all c_i arbitrary over C',
        'scope':'AUTHOR-PROOF fixed sparse-P family with entire bounded Q support; not the full degree72/108 sector',
        'elapsed_seconds':round(time.perf_counter()-start,6),
        'file_sha256':{str(p.relative_to(BASE)):hashlib.sha256(p.read_bytes()).hexdigest()
                       for p in [BASE/'compiler'/'mate.py',Path(__file__),BASE/'verifier'/'dual_independent.py']}}
(BASE/'certificates'/'run-002.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
