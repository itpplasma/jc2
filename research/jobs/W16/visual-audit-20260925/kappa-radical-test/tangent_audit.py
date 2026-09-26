#!/usr/bin/env python3
"""Rational tangent-space audit at the origin of the frozen carrier."""
import ast,hashlib,json,pathlib,re,sys
from fractions import Fraction
sys.setrecursionlimit(10000)
H=pathlib.Path(__file__).resolve().parent
fr=json.loads((H/'freeze.json').read_text());mp=H/fr['source_manifest'];man=json.loads(mp.read_text())
assert hashlib.sha256(mp.read_bytes()).hexdigest()==fr['source_manifest_sha256']
rr={x['path']:x for x in man['sources']}
for x in fr['sources']:
 d=(H/x['frozen_copy']).read_bytes();r=rr[x['source_path']]
 assert len(d)==x['bytes']==r['bytes'] and hashlib.sha256(d).hexdigest()==x['sha256']==r['sha256']
def add(a,b,s=1):
 r=dict(a)
 for m,c in b.items():r[m]=r.get(m,Fraction(0))+s*c
 return {m:c for m,c in r.items() if c}
def mul(a,b):
 r={}
 for m,c in a.items():
  for n,d in b.items():
   e=dict(m)
   for v,k in n:e[v]=e.get(v,0)+k
   q=tuple(sorted((v,k) for v,k in e.items() if k));r[q]=r.get(q,Fraction(0))+c*d
 return {m:c for m,c in r.items() if c}
def power(a,n):
 r={():Fraction(1)}
 while n:
  if n&1:r=mul(r,a)
  n//=2
  if n:a=mul(a,a)
 return r
def ev(n):
 if isinstance(n,ast.Expression):return ev(n.body)
 if isinstance(n,ast.Constant) and isinstance(n.value,int):return {():Fraction(n.value)} if n.value else {}
 if isinstance(n,ast.Name):return {((n.id,1),):Fraction(1)}
 if isinstance(n,ast.UnaryOp):
  a=ev(n.operand)
  if isinstance(n.op,ast.UAdd):return a
  if isinstance(n.op,ast.USub):return {m:-c for m,c in a.items()}
 if isinstance(n,ast.BinOp):
  a,b=ev(n.left),ev(n.right)
  if isinstance(n.op,ast.Add):return add(a,b)
  if isinstance(n.op,ast.Sub):return add(a,b,-1)
  if isinstance(n.op,ast.Mult):return mul(a,b)
  if isinstance(n.op,ast.Div):return {m:c/b[()] for m,c in a.items()} if set(b)=={()} and b[()] else (_ for _ in ()).throw(ValueError('denominator'))
  if isinstance(n.op,ast.Pow):return power(a,int(b[()])) if set(b)=={()} and b[()]>=0 and b[()].denominator==1 else (_ for _ in ()).throw(ValueError('power'))
 raise ValueError(ast.dump(n))
def parse(s):return ev(ast.parse(s.replace('^','**'),mode='eval'))
src=(H/'sources/unsaturated_radical_quotient.sing').read_text()
vars=[v for v in re.search(r'ring\s+R\s*=\s*0,\((.*?)\),dp;',src,re.S).group(1).split(',') if v!='b0_0']
rows=[parse(x.strip()) for x in re.search(r'ideal\s+I\s*=\s*(.*?);',src,re.S).group(1).split(',')]
M=[];constants=[]
for p in rows:
 c=p.get((),Fraction(0)); row=[p.get(((v,1),),Fraction(0)) for v in vars]
 if c or any(row):M.append(row);constants.append(c)
# Reduced row echelon form over Q.
A=[r[:] for r in M]; pivots=[];rank=0
for j in range(len(vars)):
 i=next((i for i in range(rank,len(A)) if A[i][j]),None)
 if i is None:continue
 A[rank],A[i]=A[i],A[rank];d=A[rank][j];A[rank]=[x/d for x in A[rank]]
 for k in range(len(A)):
  if k!=rank and A[k][j]:
   d=A[k][j];A[k]=[x-d*y for x,y in zip(A[k],A[rank])]
 pivots.append(j);rank+=1
 if rank==len(A):break
free=[j for j in range(len(vars)) if j not in pivots]
basis=[]
for j in free:
 v=[Fraction(0)]*len(vars);v[j]=1
 for i,p in enumerate(pivots):v[p]=-A[i][j]
 basis.append(v)
ue=json.loads((H/'sources/inputs/modular-certificate-20260925/unit_elimination.json').read_text())
kappa=parse(ue['kappa_expression'])
def evalp(p,v):
 total=Fraction(0)
 for m,c in p.items():
  z=c
  for name,e in m:z*=v[vars.index(name)]**e
  total+=z
 return total
active=set('a1_0 a1_3 a2_5 b1_0 b1_3 b2_5 b3_7 b4_9 b5_11'.split())
print('origin_constant_rows',sum(c!=0 for c in constants))
print('linear_constraints',len(M),'jacobian_rank',rank,'tangent_dimension',len(free))
print('tangent_free_variables',','.join(vars[j] for j in free))
print('active_tangent_free',','.join(vars[j] for j in free if vars[j] in active))
values=[evalp(kappa,v) for v in basis]
print('kappa_on_basis_nonzero',sum(q!=0 for q in values),'of',len(values))
if any(values):
 j=values.index(next(q for q in values if q))
 print('witness_tangent_variable',vars[free[j]],'kappa_value',str(values[j]))
else:
 print('kappa_on_basis_all_zero=true')
