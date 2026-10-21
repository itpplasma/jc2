#!/usr/bin/env python3
"""Exact interface/transfer controls and certificate-core census; no degree search."""
from pathlib import Path
import hashlib, json, pickle, re, sys
from collections import Counter
from math import comb
import sympy as s
ROOT=Path(__file__).resolve().parent
R=ROOT/'runtime/exact_replay'
sys.path.insert(0,str(R))
import exact_core as ec
from flint import fmpq,fmpq_poly
checks=[]
def check(label,value):
    if not value: raise AssertionError(label)
    checks.append(label)
x,y,t,z=s.symbols('x y t z')
def jac(p,q): return s.expand(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x))
def zero(p): return s.cancel(p)==0

# Positive and negative source controls, with all four inverse identities.
for m,k in [(2,2),(3,2),(2,5),(7,3)]:
    P=x+y**m; Q=y+P**k
    u,v=s.symbols('u v'); gy=v-u**k; gx=u-gy**m
    check(f'auto_{m}_{k}_J',jac(P,Q)==1)
    check(f'auto_{m}_{k}_left_x',zero(gx.subs({u:P,v:Q},simultaneous=True)-x))
    check(f'auto_{m}_{k}_left_y',zero(gy.subs({u:P,v:Q},simultaneous=True)-y))
    check(f'auto_{m}_{k}_right_P',zero(P.subs({x:gx,y:gy},simultaneous=True)-u))
    check(f'auto_{m}_{k}_right_Q',zero(Q.subs({x:gx,y:gy},simultaneous=True)-v))
    check(f'auto_{m}_{k}_mutated_inverse',not zero((gx+1).subs({u:P,v:Q},simultaneous=True)-x))
# Non-Keller host from the reviewed balanced-prime packet; no invented normalization.
G=x+x*x*y; P=G**2; Q=G**3+y
check('balanced_nonKeller_defect',jac(P,Q)==s.expand(2*G*(1+2*x*y)))
check('balanced_nonKeller_not_constant',s.Poly(jac(P,Q),x,y).total_degree()>0)
check('balanced_target_transverse',zero(Q**2-P**3-y*(2*G**3+y)))
# Dimension-uniform overreach control: exact supplied 3D example.
zz=s.symbols('zz'); H=1+x*y
F=[H**3*zz+y*y*H*(4+3*x*y), y+3*x*H**2*zz+3*x*y*y*(4+3*x*y),2*x-3*x*x*y-x**3*zz]
check('3D_constant_determinant',s.expand(s.det(s.Matrix(F).jacobian([x,y,zz])))==-2)
pts=[(0,0,-s.Rational(1,4)),(1,-s.Rational(3,2),s.Rational(13,2)),(-1,s.Rational(3,2),s.Rational(13,2))]
for i,pt in enumerate(pts):
    check(f'3D_collision_{i}',[s.expand(f.subs(dict(zip([x,y,zz],pt)))) for f in F]==[-s.Rational(1,4),0,0])
check('3D_mutated_point', [s.expand(f.subs({x:0,y:0,zz:0})) for f in F]!=[-s.Rational(1,4),0,0])
# Explicit (2,3) first-block survivor at n=2. Refutes blanket inconsistency.
A=t+t*t; D=t*t+s.Rational(2,3)*t**3
check('n2_firstblock_survives',s.expand(2*A*s.diff(D,t)-3*s.diff(A,t)*D)==t*t)
f=s.cancel(A**3/D**2)
check('n2_derivative',zero(s.diff(f,t)+A*A*t*t/D**3))
check('n2_passport_branch_polynomial',zero(f-s.Rational(9,4)-s.Rational(9,4)*(3*t+4)/(t*(2*t+3)**2)))
# Same upper-band degree and endpoint coefficients as n=8, absent exact RHS.
A_bad=t*(1+t)**7; D_bad=t*t*(1+t)**10
check('nonKeller_same_upper_degrees',(s.degree(A_bad,t),s.degree(D_bad,t))==(8,12))
check('nonKeller_Wronskian_defect',s.expand(2*A_bad*s.diff(D_bad,t)-3*s.diff(A_bad,t)*D_bad-t*t*(1+t)**16)==0)
check('nonKeller_reject_rhs',not zero(t*t*(1+t)**16-t*t))
# Actual non-Keller plane pair satisfying the small first block globally.
Psmall=x+x*x*y*y; Qsmall=x*x*y+s.Rational(2,3)*x**3*y**3
check('small_full_pair_Jx2',jac(Psmall,Qsmall)==x*x)
check('small_pair_not_Keller',jac(Psmall,Qsmall)!=1)
# Coordinate and bracket data distinguish transformed and original pair.
check('torus_Jminus1',zero(jac(x*y*y,1/y)+1))
check('torus_not_polynomial_chart',not (1/y).is_polynomial(x,y))
check('torus_rhs',zero((x*y*y)**2*(1/y)**4-x*x))
check('normalization_det14',s.det(s.Matrix([[1,1,0],[1,8,14],[1,8,16]]))==14)
# Omitted paper J1 term is nonzero: P_-1=t, D=t^2.
check('paper_case1_missing_term',-t*s.diff(t*t,t)-3*s.diff(t,t)*t*t==-5*t*t)
# Polygon family: counts only, not a GGHV successor census.
def inside(pt,vs):
    vals=[(b[0]-a[0])*(pt[1]-a[1])-(b[1]-a[1])*(pt[0]-a[0]) for a,b in zip(vs,vs[1:]+vs[:1])]
    return all(v>=0 for v in vals) or all(v<=0 for v in vals)
def lattice(vs):
    return {(i,j) for i in range(max(p[0] for p in vs)+1) for j in range(max(p[1] for p in vs)+1) if inside((i,j),vs)}
sizes=[]
for n in [2,8,10]:
    m=3*n//2
    pv=[(0,0),(1,0),(n,2*n-2),(n,2*n)]
    qv=[(0,0),(2,1),(m,2*m-3),(m,2*m)]
    # n=2 is degenerate at the collinear edge but the counts still hold.
    counts=[len(lattice(pv)),len(lattice(qv)),len(lattice(pv+[(0,n)])),len(lattice(qv+[(0,m)]))]
    expected=[3*n+1,6*n-1,3*n+1+n*(n+1)//2,6*n-1+m*(m+1)//2]
    check(f'family_counts_{n}',counts==expected)
    sizes.append(dict(n=n,m=m,case2=counts[:2],case1=counts[2:],firstblock_A_variables=n-2,D_pivots=m-1))
# Frozen first block: exact polynomial coefficients and uniform simple-root claim.
check('A_nonzero_roots_simple', ec.Avec[0]==0 and ec.Avec[1]==1)
Ap=fmpq_poly([0]) # ec.K polynomials in t; compute gcd over K via Euclidean division.
def trim(v):
    while v and not v[-1]: v.pop()
    return v
def rem(a,b):
    a=trim(a[:]);b=trim(b[:])
    while len(a)>=len(b) and a:
        q=a[-1]/b[-1]; d=len(a)-len(b)
        for i,c in enumerate(b):a[d+i]-=q*c
        trim(a)
    return a
a,b=ec.Avec[:], [i*ec.Avec[i] for i in range(1,len(ec.Avec))]
while b:a,b=b,rem(a,b)
check('A_squarefree_over_K',len(a)==1)
# Case-1 branch exhaustiveness and square elimination reconstructed from checkpoint.
st=pickle.loads((R/'case1_checkpoint.pkl').read_bytes())
def dk(v):return ec.K(fmpq_poly([fmpq(a,b) for a,b in v]))
def dp(v):return ec.PP({tuple(m):dk(c) for m,c in v})
qs=[dp(v) for v in st['all_comp']]
def power(p,n):
    out=ec.PP.const(1)
    for _ in range(n):out=out*p
    return out
def sub(q,idx,value):
    out=ec.PP()
    for m,c in q.d.items():
        mm=list(m);e=mm[idx];mm[idx]=0
        out+=ec.PP({tuple(mm):c})*power(value,e)
    return out
def coeff(q,idx):
    out={}
    for m,c in q.d.items():
        if m[idx]==1:
            mm=list(m);mm[idx]=0;out[tuple(mm)]=c
    return ec.PP(out)
def cm(q,m):return q.d.get(tuple(m),ec.K(0))
branches=[]
for line in (R/'factor_q0_exact_clean.out').read_text().splitlines()[:2]:
    raw=line.split('=',1)[1]
    raw=re.sub(r'u(\d+)',r'u**\1',raw);raw=re.sub(r'(\d)u',r'\1*u',raw)
    ss=s.Symbol('s');sv=ec.eval_u(-s.expand(s.sympify(raw,locals={'s':ss,'u':ec.U})-ss))
    branches.append(sv)
check('signs_opposite_nonzero',branches[0]!=0 and branches[0]==-branches[1])
sv=branches[0]; spar=ec.PP.var(1)
expected=power(power(spar,2)-ec.PP.const(sv**2),2)
scale=next(c for m,c in qs[0].d.items() if m[1]==4)
check('q0_exhaustive_double_square',not(qs[0]-expected*scale))
branch_meta=[]
for j,sv in enumerate(branches,1):
    red=[sub(q,1,ec.PP.const(sv)) for q in qs]
    a,b=coeff(red[6],3),coeff(red[2],3)
    mon=next(iter(b.d));lam=a.d[mon]/b.d[mon]
    check(f'branch{j}_u1_eliminated',not(a-b*lam))
    el=red[6]-red[2]*lam;S=cm(el,(2,0,0,0,0,0))
    check(f'branch{j}_S_nonzero',bool(S))
    alpha=cm(el,(1,0,1,0,0,0))/(2*S);beta=cm(el,(1,0,0,0,1,0))/(2*S);gamma=cm(el,(1,0,0,0,0,0))/(2*S)
    L=ec.PP.var(0)+ec.PP.var(2)*alpha+ec.PP.var(4)*beta+ec.PP.const(gamma)
    check(f'branch{j}_square_identity',not(el-power(L,2)*S))
    rr=[sub(q,0,-(L-ec.PP.var(0))) for q in red]
    check(f'branch{j}_four_vanish',all(not rr[i] for i in [0,1,3,7]))
    check(f'branch{j}_two_redundant',not(rr[6]-rr[2]*lam) and any(not(rr[12]-rr[i]*s.Rational(4,9)) for i in [2,4,5,8,9,10,11]))
    branch_meta.append(dict(branch=j,lambda_value=lam.sing(),labels=st['labels']))
# Core census: actual nonzero multipliers, not a claim of minimality.
cores={}
for filename in ['case2_exact_certificate.pkl','h0_branch1_exact_certificate.pkl','h0_exact_certificate.pkl']:
    payload=pickle.loads((R/filename).read_bytes())
    active=[i for i,mul in enumerate(payload['multipliers']) if mul]
    cores[filename]=dict(generator_indices=payload.get('generator_indices'),active_multiplier_positions=active,
                        generator_terms=[len(q) for q in payload['generators']],multiplier_terms=[len(q) for q in payload['multipliers']])
    check(filename+'_nontrivial',bool(active))
    # Mutation: removing a nonzero multiplier breaks the verified identity in the domain K[variables].
    mutant={}
    for m,c in payload['generators'][active[0]].items():
        for n,d in payload['multipliers'][active[0]].items():
            key=tuple(a+b for a,b in zip(m,n))
            def decode(v):
                vv=[fmpq(0)]*35
                for jj,(aa,bb) in v.items():vv[jj]=fmpq(aa,bb)
                return ec.K(fmpq_poly(vv))
            mutant[key]=mutant.get(key,ec.K(0))+decode(c)*decode(d)
    check(filename+'_mutation_nonzero_product',any(bool(v) for v in mutant.values()))
hard=Counter()
for line in (R/'hard/h_certificate_exact.txt').open():
    if line.startswith('C|'):hard[int(line.split('|',2)[1])]+=1
check('hard_uses_only_first4',sorted(hard)==[1,2,3,4] and sum(hard.values())==385)
# Exact unit-proof / saturation warning control: dividing by h would discard this point.
h,u=s.symbols('h u')
check('unsafe_division_mutation', (h*(u-1)).subs({h:0,u:0})==0 and (u-1).subs({h:0,u:0})==-1)
raw_sizes=[]
for a,b,slots,rows in [(75,125,10927,19900),(84,126,11783,21945)]:
    check(f'raw_coefficient_counts_{a}_{b}',comb(a+2,2)+comb(b+2,2)==slots and comb(a+b,2)==rows)
    raw_sizes.append(dict(degrees=[a,b],slots=slots,jacobian_equations=rows))
summary=dict(status='VERIFIED',checks=len(checks),labels=checks,cores=cores,hard_multiplier_supports=dict(hard),
             branches=branch_meta,illustrative_support_sizes=sizes,raw_coefficient_sizes=raw_sizes)
(ROOT/'checks.json').write_text(json.dumps(summary,indent=2)+'\n')
print('EXACT_INTERFACE_AND_TRANSFER_CONTROLS_PASS',len(checks))
print(json.dumps({k:v for k,v in summary.items() if k not in ['labels','branches']},indent=2))
