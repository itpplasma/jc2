#!/usr/bin/env python3
"""Exact scope/coverage audit and section-5 calibration. No search theorem."""
from pathlib import Path
import hashlib, json, math, itertools
import sympy as sp
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
s,y,u,t,z,x,r,q=sp.symbols('s y u t z x r q')
checks=[]
def record(name, condition, scope):
    if not bool(condition):
        raise AssertionError(f'{name}: {scope}')
    checks.append({'name':name,'status':'VERIFIED','scope':scope})
def eq(name,a,b,scope):
    record(name,sp.cancel(sp.expand(a-b))==0,scope)
def jac(a,b,vars=(s,y)):
    v,w=vars
    return sp.expand(sp.diff(a,v)*sp.diff(b,w)-sp.diff(a,w)*sp.diff(b,v))
def val(expr):
    expr=sp.cancel(sp.expand(expr))
    if expr==0: return sp.oo
    numer,denom=sp.fraction(expr)
    return min(k[0] for k,c in sp.Poly(numer,t).terms())-min(k[0] for k,c in sp.Poly(denom,t).terms())
# Coverage is checked against the supplied inventories, not an arbitrary new quota.
manifest=json.loads((HERE/'classifications.json').read_text())
kills=json.loads((HERE/'kills.json').read_text())
record('consistency_gate',manifest['consistency_gate']['classification']=='NOT COVERED' and
       len(manifest['consistency_gate']['reviewed_scopes'])==6,'Six reviewed scopes retain exact/global input; this checks the recorded verdict, not their theorem proofs.')
arch=json.loads((HERE/'inputs/research/experiments/source-first/archived-idea-banks-rescreen-20261021/screen.json').read_text())
expected={member for group in arch['rows'] for member in group['ids']}
actual=[entry['member_id'] for entry in manifest['archived_formulations']]
record('all_archived_ids_once',len(actual)==len(set(actual))==202 and set(actual)==expected,'Exact coverage of all 202 archived formulations.')
for old in arch['rows']:
    new=next(row for row in manifest['rows'] if row['id']==old['id'])
    record('coverage_'+old['id'],new['members']==old['ids'],'Original group membership is preserved; direct snapshot locations are separately recorded.')
for prefix,total in [('P',10),('L',36),('E',9),('GS',5)]:
    got=[row for row in manifest['rows'] if row['id'].startswith(prefix) and row['id'][len(prefix):].isdigit()]
    record('coverage_'+prefix,len(got)==total,'Coverage of the supplied table/formulation namespace.')
record('kill_list_exact',kills['KILLED']==[row for row in manifest['rows'] if row['classification']=='KILLED'], 'Every KILLED row must appear in kills.json.')
record('conditional_list_exact',kills['CONDITIONAL']==[row for row in manifest['rows'] if row['classification']=='CONDITIONAL'],'Every CONDITIONAL row must appear in kills.json.')
# Intentionally no killed rows; never silently invent a witness for an unproved match.
record('no_unchecked_kills',kills['KILLED']==[] and kills['CONDITIONAL']==[],'No supplied full proposal was certified to meet the finite-only criterion; no row-level contradiction evaluator is claimed.')
for rel,digest in json.loads((HERE/'input-hashes.json').read_text()).items():
    record('input_'+rel,hashlib.sha256((HERE/'inputs'/rel).read_bytes()).hexdigest()==digest,'Original read bytes preserved in owned snapshots; not mathematical evidence by hash.')
# Exact recurrence for the existing polynomial maps in no-go section 5.
parameters=[(1,1,1,0),(1,2,1,0),(1,1,2,1),(1,2,2,1),(2,1,1,0),(2,1,2,1),(2,3,1,0),(3,2,2,1)]
family_records=[]
for M,a,n,ell in parameters:
    b=a+(n-1)*M; i=ell*a-(n-1); j=1+ell*M; C0=(-1)**(ell+1)*b
    record(f'valid_{M}_{a}_{n}_{ell}',math.gcd(M,a)==1 and min(M,a,n)>0 and i>=0,'Section-5 admissible parameters, no e>1 assumption.')
    U=1+s**a*y**M; g=s**n*U; h0=s**i*y**j
    B=(u-1)**ell*(n*j+(n*j+b)*(u-1))
    D=n*M*(u-1)**(ell+1)*u
    eq(f'B0_{M}_{a}_{n}_{ell}',B.subs(u,0),C0,'Nonzero constant coefficient for the same source pair.')
    for N in (0,2,4):
        F=sp.Integer(1)
        for k in range(1,N+1):
            defect=sp.Poly(sp.expand(B*F+D*sp.diff(F,u)-C0),u).coeff_monomial(u**k)
            pivot=(-1)**(ell+1)*(b+n*M*k)
            record(f'pivot_{M}_{a}_{n}_{ell}_{N}_{k}',pivot!=0,'Exact recurrence pivot; universal nonvanishing follows from positive b,n,M.')
            F=sp.expand(F-defect/sp.Integer(pivot)*u**k)
        expected_J=sp.expand((B*F+D*sp.diff(F,u))/C0)
        H=sp.expand(h0*F.subs(u,U)/C0)
        J=jac(g,H)
        tag=f'{M}_{a}_{n}_{ell}_{N}'
        eq('source_J_'+tag,J,expected_J.subs(u,U),'Direct determinant of BOTH complete polynomial outputs on C[s,y], not a synthetic source.')
        defect_poly=sp.Poly(expected_J-1,u)
        first=min(k[0] for k,c in defect_poly.terms())
        record('keller_order_'+tag,first>=N+1 and defect_poly.as_expr()!=0,'Exact nonzero polynomial defect has valuation at least (N+1)nM; finite order never means exact Keller.')
        record('nonconstant_J_'+tag,sp.Poly(J,s,y).total_degree()>0,'Every constructed whole-plane map is non-Keller.')
        record('source_values_'+tag,a*j-M*i==b and F.subs(u,0)==1,'For the marked binomial valuation, v(h0)=b and F(U) is a unit; e=b, residue degree one by the proof in result.md.')
        if M==1:
            chart={s:1/t,y:-t**a+z*t**(a+n)}
            eq('g_chart_'+tag,g.subs(chart,simultaneous=True),z,'Independent exact rational valuation chart for M=1; same polynomial source.')
            Hchart=sp.expand(H.subs(chart,simultaneous=True))
            Jchart=sp.expand(J.subs(chart,simultaneous=True))
            record('normal_index_'+tag,val(Hchart)==b and val(Jchart-1)>=n*(N+1),'Direct Laurent valuation of actual outputs, including e=1.')
        family_records.append(dict(M=M,a=a,n=n,ell=ell,N=N,e=b,source_values=[-M,a],residue_degree=1,boundary_image='H_N=0',defect_u_order=int(first),claim_status='VERIFIED exact sample; normalization marking proved in result.md'))
# Closed balanced case with an exact rational mate, finite original derivatives and finite Hamiltonian iterates.
g=s+s*s*y; U=1+s*y; exact_mate=1/s
chart={s:1/t,y:z*t*t-t}
eq('rational_exact_mate',jac(g,exact_mate),1,'Rational marked germ has J=1 exactly, but does not give two polynomial outputs.')
record('rational_mate_rejected',sp.fraction(exact_mate)[1]==s,'Q=1/s is NOT in C[s,y]; never merge this chart with a different polynomial control.')
for K,derivative_order in itertools.product((1,3),(0,1,2)):
    N=K+2*derivative_order+1
    H=sp.expand(-y*sum(U**k for k in range(N+1)))
    tag=f'K{K}_r{derivative_order}_N{N}'
    eq('balanced_defect_'+tag,jac(g,H),1-(N+2)*U**(N+1),'Section 5.3, nonzero defect retained as an exact polynomial.')
    eq('balanced_H_chart_'+tag,H.subs(chart,simultaneous=True),t*(1-(z*t)**(N+1)),'Balanced (-1,1), normal index e=1, generic line image.')
    for ds in range(derivative_order+1):
        for dy in range(derivative_order-ds+1):
            delta=sp.diff(H-exact_mate,s,ds,y,dy)
            record(f'finite_source_jet_{tag}_{ds}_{dy}',val(delta.subs(chart,simultaneous=True))>=K,'Finite ORIGINAL source derivatives agree below K with the marked rational exact-mate datum; no all-order identity inferred.')
    for order in range(derivative_order+1):
        delta=sp.diff(-z**(N+1)*t**(N+2),t,order)
        record(f'finite_hamiltonian_{tag}_{order}',val(delta)>=K,'With g=z, J(g,-)=partial_t in this exact chart; a finite number of iterates is compatible.')
# Negative control: forgetting the correction does not even give boundary J=+1.
raw_J=jac(g,y)
eq('negative_raw_J',raw_J,1+2*s*y,'Uncorrected pair is polynomial but non-Keller.')
eq('negative_raw_residue',sp.expand(raw_J.subs(chart,simultaneous=True)).coeff(t,0),-1,'Reject raw pair for prescribed boundary J=1; do not silently rescale one datum.')
H0=-y
mutated=H0+y
record('wrong_output_mutation_rejected',jac(g,mutated)==0,'Deliberately mutated second output destroys dominance and the Keller-order datum.')
mutated=2*H0
record('wrong_constant_mutation_rejected',val((jac(g,mutated)-1).subs(chart,simultaneous=True))==0,'Doubling the second output changes the Jacobian residue to 2; finite-order acceptance must reject it.')
# Positive controls: genuine unrestricted-family two-shear automorphisms, four compositions.
for m,k in ((2,2),(3,4),(5,2)):
    P=x+y**m; Q=y+P**k
    invx=r-(q-r**k)**m; invy=q-r**k
    eq(f'auto_J_{m}_{k}',jac(P,Q,(x,y)),1,'Exact polynomial Keller positive control; has no affine missing prime.')
    eq(f'auto_inverse_x_{m}_{k}',invx.subs({r:P,q:Q},simultaneous=True),x,'First inverse composition.')
    eq(f'auto_inverse_y_{m}_{k}',invy.subs({r:P,q:Q},simultaneous=True),y,'Second inverse composition.')
    eq(f'auto_forward_P_{m}_{k}',P.subs({x:invx,y:invy},simultaneous=True),r,'Third inverse composition.')
    eq(f'auto_forward_Q_{m}_{k}',Q.subs({x:invx,y:invy},simultaneous=True),q,'Fourth inverse composition.')
report={'status':'VERIFIED exact calibration and source-coverage checks','checks':checks,'family_samples':family_records,
        'killed_row_checks':[],'conditional_rows':[],'scope_limit':'No KILLED rows certified. Finite parameter samples are not a universal theorem or independent theorem review.'}
(HERE/'checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':'VERIFIED PASS','exact_checks':len(checks),'family_samples':len(family_records),'killed_rows':0,'conditional_rows':0,'reviewed_scope_conflicts':0}))
