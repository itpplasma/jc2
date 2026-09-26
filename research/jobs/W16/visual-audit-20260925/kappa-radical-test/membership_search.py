#!/usr/bin/env python3
"""Exact bounded-degree Q-linear search for kappa membership in J."""
import ast,hashlib,json,pathlib,re,sys
from fractions import Fraction
sys.setrecursionlimit(20000)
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
def scale(a,c):return {m:c*v for m,v in a.items() if c*v}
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
  if isinstance(n.op,ast.USub):return scale(a,Fraction(-1))
 if isinstance(n,ast.BinOp):
  a,b=ev(n.left),ev(n.right)
  if isinstance(n.op,ast.Add):return add(a,b)
  if isinstance(n.op,ast.Sub):return add(a,b,-1)
  if isinstance(n.op,ast.Mult):return mul(a,b)
  if isinstance(n.op,ast.Div):return {m:c/b[()] for m,c in a.items()} if set(b)=={()} and b[()] else (_ for _ in ()).throw(ValueError('denominator'))
  if isinstance(n.op,ast.Pow):return power(a,int(b[()])) if set(b)=={()} and b[()]>=0 and b[()].denominator==1 else (_ for _ in ()).throw(ValueError('power'))
 raise ValueError(ast.dump(n))
def parse(s):return ev(ast.parse(s.replace('^','**'),mode='eval'))
def encode(poly):return [{'monomial':[[v,e] for v,e in m],'num':c.numerator,'den':c.denominator} for m,c in sorted(poly.items())]
src=(H/'sources/unsaturated_radical_quotient.sing').read_text()
rows=[parse(x.strip()) for x in re.search(r'ideal\s+I\s*=\s*(.*?);',src,re.S).group(1).split(',')]
ue=json.loads((H/'sources/inputs/modular-certificate-20260925/unit_elimination.json').read_text())
target=parse(ue['kappa_expression'])
vars=('a1_0','a1_3','a2_5','b1_0','b1_3','b2_5','b3_7','b4_9','b5_11')
mon_order=lambda m:tuple(dict(m).get(v,0) for v in sorted({v for p in rows for mm in p for v,e in mm}))
# multiplier monomials: 1 and each active variable (degree at most one).
mults=[()] + [((v,1),) for v in vars]
basis={};next_col=0
for i,row in enumerate(rows,1):
 for mon in mults:
  q=mul({mon:Fraction(1)},row)
  if not q:continue
  vec=dict(q);combo={next_col:Fraction(1)}
  while vec:
   pivot=min(vec,key=mon_order)
   if pivot not in basis:
    c=vec[pivot];vec=scale(vec,1/c);combo={j:a/c for j,a in combo.items() if a}
    basis[pivot]=(vec,combo);break
   bpoly,bcombo=basis[pivot];c=vec[pivot];vec=add(vec,bpoly,-c)
   for j,a in bcombo.items():combo[j]=combo.get(j,Fraction(0))-c*a
   combo={j:a for j,a in combo.items() if a}
  next_col+=1
res=dict(target);cert={}
while res:
 p=min(res,key=mon_order)
 if p not in basis:break
 poly,comb=basis[p];c=res[p];res=add(res,poly,-c)
 for j,a in comb.items():cert[j]=cert.get(j,Fraction(0))+c*a
cert={j:c for j,c in cert.items() if c}
print('ROWS',len(rows),'MULTIPLIERS_PER_ROW',len(mults),'COLUMNS',next_col,'BASIS_RANK',len(basis),'RESIDUAL_TERMS',len(res))
if not res:
 mults_by_row={}
 for col,c in cert.items():
  i,mi=divmod(col,len(mults));m=mults[mi];p={m:c}
  mults_by_row[i+1]=add(mults_by_row.get(i+1,{}),p)
 total={}
 for i,p in mults_by_row.items():total=add(total,mul(p,rows[i-1]))
 assert total==target
 data={'claim':'kappa in J','source_row_multipliers':[{'row_1based':i,'polynomial':encode(p)} for i,p in sorted(mults_by_row.items())]}
 (H/'kappa-membership-linear-certificate.json').write_text(json.dumps(data,indent=2)+'\n')
 print('KAPPA_IN_J=YES','NONZERO_ROW_MULTIPLIERS',len(mults_by_row))
else:
 print('KAPPA_IN_LINEAR_MULTIPLIER_SPAN=NO')
 print('RESIDUAL=',json.dumps(encode(res),separators=(',',':')))
