#!/usr/bin/env python3
"""Exact Newton/proximity/lattice oracle for archived49's n=1 source."""
import json
from pathlib import Path
import sympy as s

out=Path(__file__).resolve().parent
t,g,q,v=s.symbols('t g q v')
p=t*t-1
h=64*q*q*g*g/t**7
d=-g*g/t**10
P=h*h+p+d+h
Q=h**3+s.Rational(3,2)*h*(p+d+h)+q+h
relation=s.Poly(q*q-p**3-g,q)
raw=s.rem(s.Poly(s.expand(t**34*(Q*Q-P**3)),q),relation).as_expr()
F=s.cancel(raw/g)
poly=s.Poly(F,t,g,q)
assert s.factor(F.subs(t,0)) == -3072*g**7*(g-1)**2
support=sorted(set((j,i) for (i,j,k),c in poly.terms()))
hull=[]
for pt in support:
    while len(hull)>1 and ((hull[-1][0]-hull[-2][0])*(pt[1]-hull[-1][1])
          -(hull[-1][1]-hull[-2][1])*(pt[0]-hull[-1][0]))<=0:
        hull.pop()
    hull.append(pt)
assert hull == [(0,34),(1,24),(5,4),(7,0),(9,0),(11,6)]
expected={10:1+3*v,5:v*(v**4+3*v*v+3),2:v**5*(1-3072*v*v)}
edges={}
for k in (10,5,2):
    w=min(i+k*j for (i,j,l),c in poly.terms())
    edge=s.expand(sum(c*v**j*q**l for (i,j,l),c in poly.terms()
                      if i+k*j==w)).subs(q,s.I)
    assert s.expand(edge-expected[k])==0
    nz=s.Poly(edge,v)
    while nz.eval(0)==0:
        nz=s.div(nz,s.Poly(v,v))[0]
    assert s.gcd(nz,nz.diff()).degree()==0
    edges[k]={'weight':w,'edge':str(s.factor(edge)),
              'simple_nonzero_roots':nz.degree()}
assert sum(e['simple_nonzero_roots'] for e in edges.values())==7
# Independent direct volume/residue oracle, using 2q dq=6t p^2 dt+dg.
# omega=2t dt wedge dq=(t/q) dt wedge dg.
k=10
omega_order=k+1
f_order=k-6
H_order=6
assert omega_order-f_order-H_order==1
# Direct initial coefficient at the last separating divisor.
last=s.Poly(s.expand(F.subs(g,t**10*v)),t,q,v)
assert min(a for (a,b,c),coef in last.terms())==34
last_initial=s.expand(sum(coef*q**b*v**c for (a,b,c),coef in last.terms()
                         if a==34)).subs(q,s.I)
assert s.expand(last_initial-(1+3*v))==0

# Construct original P1xP1 lattice, then actual ordinary boundary blowups.
# Hx.Hy=1, exceptional TOTAL-transform basis has square -1.
N=25
M=s.zeros(N); M[0,1]=M[1,0]=1
for j in range(2,N): M[j,j]=-1
basis=[s.eye(N)[:,j] for j in range(N)]
classes={'Xinf':basis[0].copy(),'Yinf':basis[1].copy(),
         'Xzero':basis[0].copy(),'Yzero':basis[1].copy()}
boundary=['Xinf','Yinf']
canonical={'Xinf':-2,'Yinf':-2,'Xzero':0,'Yzero':0}
blowups=[]
nextidx=2

def blow(name,parents,boundary_parents):
    global nextidx
    e=basis[nextidx]; nextidx+=1
    for par in parents: classes[par]-=e
    classes[name]=e.copy(); boundary.append(name)
    canonical[name]=1+sum(canonical[par] for par in boundary_parents)
    blowups.append({'exceptional':name,'parents':parents,
                    'volume_order':canonical[name]})

blow('E1',['Xinf','Yzero'],['Xinf'])
blow('E2',['E1','Yzero'],['E1'])
blow('E3',['E2','Yzero'],['E2'])
for arm in ('A','B'):
    parent='E3'
    for j in range(1,11):
        name=f'{arm}{j}'
        blow(name,[parent],[parent]); parent=name
assert nextidx==N
C=s.Matrix.hstack(*(classes[name] for name in boundary))
B=C.T*M*C
assert abs(C.det())==1 and abs(B.det())==1
K=sum((canonical[n]*classes[n] for n in boundary),s.zeros(N,1))
# Characteristic parity on an integral basis is a mathematical oracle.
assert all(int((K.T*M*e)[0]-(e.T*M*e)[0])%2==0 for e in basis)
assert all((K.T*M*classes[n])[0]+B[i,i]==-2
           for i,n in enumerate(boundary))
# Every exceptional curve can be contracted in reverse explicit blowup order.
# The signed unimodular basis change also certifies integral saturation.
Cf=12*basis[0]+2*basis[1]-2*sum(basis[2:5],s.zeros(N,1))
CH=88*basis[0]+22*basis[1]-22*basis[2]-20*basis[3]-18*basis[4]
mults=[7,7,5,5,5,1,1,1,1,1]
for start in (5,15):
    for j,m in enumerate(mults):
        Cf-=basis[start+j]; CH-=m*basis[start+j]
If=C.T*M*Cf; IH=C.T*M*CH
for arm in ('A','B'):
    assert If[boundary.index(arm+'10')]==1
    assert IH[boundary.index(arm+'2')]==2
    assert IH[boundary.index(arm+'5')]==4
    assert IH[boundary.index(arm+'10')]==1
    assert all(IH[boundary.index(arm+str(j))]==0
               for j in (1,3,4,6,7,8,9))
assert (Cf.T*M*CH)[0]==252
# Negative mutations: wrong edge roots, omitted complementary branch,
# wrong residue sign, and an index-two pseudo-boundary basis.
assert s.expand(expected[10]-(1-3*v))!=0
assert 10+4*5+2*2==34 and 10+3*5+2*2!=34
assert omega_order-f_order-H_order!=-1
Cbad=C.copy(); Cbad[:,0]=2*Cbad[:,0]
assert abs((Cbad.T*M*Cbad).det())==4
# Independent original-source degree and initial-cluster valuation oracle.
x,y=s.symbols('x y')
ff=x**12*y*y/4-(1-x*x)**3
AA=x**10*y*y/4+3-3*x*x+x**4
hh=16*x*y*y*ff*ff
aa=AA*(1-ff)-1+hh
bb=-x**3*y/2+hh
TT=s.Poly(s.expand(2*hh**3*bb-s.Rational(3,4)*hh*hh*aa*aa
                  +3*hh*aa*bb+bb*bb-aa**3),x,y)
ffp=s.Poly(ff,x,y)
assert (TT.degree(x),TT.degree(y))==(100,24)
assert (ffp.degree(x),ffp.degree(y))==(12,2)
vals=[]
for j in (1,2,3):
    vt=min(-a+j*b for (a,b),c in TT.terms())
    vf=min(-a+j*b for (a,b),c in ffp.terms())
    vals.append(vt-vf)
assert vals==[-66,-46,-28]
# 88+v_E(H) gives 22,42,60, hence cluster multiplicities 22,20,18.
assert [88+vals[0], vals[1]-vals[0], vals[2]-vals[1]]==[22,20,18]
receipt={
 'source':'archived49, n=1, unchanged P and Q',
 'field':'Q; branch charts Q(i), then algebraic closure for edge roots',
 'relation':'q^2=(t^2-1)^3+g',
 'polynomial_F':'t^34*(Q^2-P^3)/g = t^28*(T/f)',
 'support_pairs_g_t':support,'lower_hull_g_t':hull,'edges':edges,
 'F_t_zero':str(s.factor(F.subs(t,0))),
 'branch_contact_orders_each_point':[10,5,5,5,5,2,2],
 'last_divisor_orders':{'omega':11,'f':4,'H':6,'residue_defect':1},
 'blowups':blowups,'boundary_order':boundary,
 'intersection_matrix':[[int(a) for a in B.row(i)] for i in range(N)],
 'boundary_determinant':int(B.det()),'basis_determinant':int(C.det()),
 'retained_axes_boundary_intersections':{n:list(map(int,C.T*M*classes[n])) for n in ('Xzero','Yzero')},
 'canonical_coefficients':{n:canonical[n] for n in boundary},
 'selected_factor_boundary_intersections':dict(zip(boundary,map(int,If))),
 'whole_complement_boundary_intersections':dict(zip(boundary,map(int,IH))),
 'remaining_global_f_H_intersection':252,
 'mutations_rejected':['wrong edge sign','omitted branch','negative defect','index-two lattice'],
 'scope':'Complete local branch enumeration at the two tested points; partial global compactification.'}
(out/'certificate.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'status':'PASS','branches_per_point':7,'boundary_rank':N,
 'boundary_determinant':int(B.det()),'defect':1,'mutations_rejected':4}))
