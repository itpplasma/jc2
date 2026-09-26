#!/usr/bin/env python3
"""Find exact rational affine equations in variables outside kappa's support."""
import ast,hashlib,json,pathlib,re,sys
from collections import Counter
from fractions import Fraction
sys.setrecursionlimit(10000)
H=pathlib.Path(__file__).resolve().parent
fr=json.loads((H/'freeze.json').read_text()); mp=H/fr['source_manifest']
manifest=json.loads(mp.read_text()); assert hashlib.sha256(mp.read_bytes()).hexdigest()==fr['source_manifest_sha256']
records={x['path']:x for x in manifest['sources']}
for x in fr['sources']:
 d=(H/x['frozen_copy']).read_bytes(); r=records[x['source_path']]
 assert len(d)==x['bytes']==r['bytes'] and hashlib.sha256(d).hexdigest()==x['sha256']==r['sha256']
def add(a,b,sgn=1):
 r=dict(a)
 for m,c in b.items():r[m]=r.get(m,Fraction(0))+sgn*c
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
  if isinstance(n.op,ast.Pow):return power(a,int(b[()])) if set(b)=={()} and b[()]>=0 and b[()].denominator==1 else (_ for _ in ()).throw(ValueError('exponent'))
 raise ValueError(ast.dump(n))
def parse(s):return ev(ast.parse(s.replace('^','**'),mode='eval'))

src=(H/'sources/unsaturated_radical_quotient.sing').read_text()
variables=re.search(r'ring\s+R\s*=\s*0,\((.*?)\),dp;',src,re.S).group(1).split(',')
rows=[parse(x.strip()) for x in re.search(r'ideal\s+I\s*=\s*(.*?);',src,re.S).group(1).split(',')]
active=set('a1_0 a1_3 a2_5 b1_0 b1_3 b2_5 b3_7 b4_9 b5_11'.split())
yvars=[v for v in variables if v!='b0_0' and v not in active]
assert len(yvars)==40 and len(rows)==177
qualified=[]
for idx,p in enumerate(rows,1):
 coeffs={};h={};valid=True
 for mon,c in p.items():
  y=[(v,e) for v,e in mon if v in set(yvars)]
  if not y:h[mon]=h.get(mon,Fraction(0))+c;continue
  if len(y)!=1 or y[0][1]!=1:valid=False;break
  v,_=y[0];rest=tuple((w,e) for w,e in mon if w!=v)
  q=coeffs.setdefault(v,{}) ;q[rest]=q.get(rest,Fraction(0))+c
 if not valid:continue
 coeffs={v:{m:c for m,c in q.items() if c} for v,q in coeffs.items()}
 if any(set(q)-{()} for q in coeffs.values()):continue
 vector=[coeffs.get(v,{}).get((),Fraction(0)) for v in yvars]
 if any(vector):qualified.append((idx,vector,{m:c for m,c in h.items() if c}))
# Exact row rank over Q, with row labels carried through elimination.
mat=[list(v) for _,v,_ in qualified]; labels=[idx for idx,_,_ in qualified]
rank=0;pivots=[]
for col in range(len(yvars)):
 pivot=next((i for i in range(rank,len(mat)) if mat[i][col]),None)
 if pivot is None:continue
 mat[rank],mat[pivot]=mat[pivot],mat[rank];labels[rank],labels[pivot]=labels[pivot],labels[rank]
 d=mat[rank][col];mat[rank]=[x/d for x in mat[rank]]
 for i in range(len(mat)):
  if i!=rank and mat[i][col]:
   c=mat[i][col];mat[i]=[a-c*b for a,b in zip(mat[i],mat[rank])]
 pivots.append(yvars[col]);rank+=1
 if rank==len(mat):break
print('ROWS',len(rows),'NONACTIVE_VARIABLES',len(yvars),'QUALIFIED_AFFINE_ROWS',len(qualified),'RANK_OVER_Q',rank)
print('PIVOT_VARIABLES',','.join(pivots))
print('FREE_NONACTIVE_VARIABLES',','.join(v for v in yvars if v not in pivots))
