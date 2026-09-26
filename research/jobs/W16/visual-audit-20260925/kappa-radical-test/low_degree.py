#!/usr/bin/env python3
"""Search exact constant-coefficient membership kappa in the 177 source rows."""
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
def scale(a,c):return {m:c*v for m,v in a.items() if c*v}
def power(a,n):
 r={():Fraction(1)}
 while n:
  if n&1:
   out={}
   for m,c in r.items():
    for q,d in a.items():
     e=dict(m)
     for v,k in q:e[v]=e.get(v,0)+k
     key=tuple(sorted((v,k) for v,k in e.items() if k));out[key]=out.get(key,Fraction(0))+c*d
   r={m:c for m,c in out.items() if c}
  n//=2
  if n:
   out={}
   for m,c in a.items():
    for q,d in a.items():
     e=dict(m)
     for v,k in q:e[v]=e.get(v,0)+k
     key=tuple(sorted((v,k) for v,k in e.items() if k));out[key]=out.get(key,Fraction(0))+c*d
   a={m:c for m,c in out.items() if c}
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
  if isinstance(n.op,ast.Mult):
   r={}
   for m,c in a.items():
    for q,d in b.items():
     e=dict(m)
     for v,k in q:e[v]=e.get(v,0)+k
     key=tuple(sorted((v,k) for v,k in e.items() if k));r[key]=r.get(key,Fraction(0))+c*d
   return {m:c for m,c in r.items() if c}
  if isinstance(n.op,ast.Div):return {m:c/b[()] for m,c in a.items()} if set(b)=={()} and b[()] else (_ for _ in ()).throw(ValueError('denominator'))
  if isinstance(n.op,ast.Pow):return power(a,int(b[()])) if set(b)=={()} and b[()]>=0 and b[()].denominator==1 else (_ for _ in ()).throw(ValueError('power'))
 raise ValueError(ast.dump(n))
def parse(s):return ev(ast.parse(s.replace('^','**'),mode='eval'))
def encode(poly):
 return [{'monomial':[[v,e] for v,e in m],'num':c.numerator,'den':c.denominator} for m,c in sorted(poly.items())]
src=(H/'sources/unsaturated_radical_quotient.sing').read_text()
variables=[v for v in re.search(r'ring\s+R\s*=\s*0,\((.*?)\),dp;',src,re.S).group(1).split(',') if v!='b0_0']
rows=[parse(x.strip()) for x in re.search(r'ideal\s+I\s*=\s*(.*?);',src,re.S).group(1).split(',')]
ue=json.loads((H/'sources/inputs/modular-certificate-20260925/unit_elimination.json').read_text())
target=parse(ue['kappa_expression'])
order={v:i for i,v in enumerate(variables)}
def mon_order(m):
 e=dict(m);return tuple(e.get(v,0) for v in variables)
# Exact sparse Gaussian elimination; each basis record carries its source-row combination.
basis={}
for i,p in enumerate(rows,1):
 v=dict(p);combo={i:Fraction(1)}
 while v:
  pivot=min(v,key=mon_order)
  if pivot not in basis:
   c=v[pivot];v=scale(v,1/c);combo={j:a/c for j,a in combo.items() if a}
   basis[pivot]=(v,combo);break
  bpoly,bcombo=basis[pivot];c=v[pivot]
  v=add(v,bpoly,-c)
  for j,a in bcombo.items():combo[j]=combo.get(j,Fraction(0))-c*a
  combo={j:a for j,a in combo.items() if a}
# Reduce target and collect an exact certificate if it lies in the rational span.
res=dict(target);certificate={}
while res:
 pivot=min(res,key=mon_order)
 if pivot not in basis:break
 bpoly,bcombo=basis[pivot];c=res[pivot]
 res=add(res,bpoly,-c)
 for j,a in bcombo.items():certificate[j]=certificate.get(j,Fraction(0))+c*a
certificate={j:c for j,c in certificate.items() if c}
print('SOURCE_ROWS',len(rows),'BASIS_RANK',len(basis),'TARGET_TERMS',len(target),'RESIDUAL_TERMS',len(res))
sum_rows={}
for i,c in certificate.items():sum_rows=add(sum_rows,{m:c*v for m,v in rows[i-1].items()})
assert add(target,sum_rows,-1)==res
reduction={'target':'kappa','source_row_coefficients':[{'row_1based':i,'num':c.numerator,'den':c.denominator} for i,c in sorted(certificate.items())],'residual':encode(res),'interpretation':'kappa - residual is the listed Q-linear combination of the 177 generators'}
(H/'kappa-linear-reduction.json').write_text(json.dumps(reduction,indent=2)+'\n')
for mon,coeff in sorted(res.items(),key=lambda x:mon_order(x[0])):
 print('RESIDUAL_TERM',mon,str(coeff))
if not res:
 total={}
 for i,c in certificate.items():total=add(total,scale(rows[i-1],c))
 assert total==target
 data={'claim':'kappa in J','row_coefficients':[{'row_1based':i,'num':c.numerator,'den':c.denominator} for i,c in sorted(certificate.items())]}
 (H/'kappa-membership-constant-certificate.json').write_text(json.dumps(data,indent=2)+'\n')
 print('KAPPA_IN_J=YES','CERTIFICATE_ROWS',len(certificate))
else:
 print('KAPPA_IN_CONSTANT_SPAN=NO','LEADING_RESIDUAL_MONOMIAL',min(res,key=mon_order),'COEFF',str(res[min(res,key=mon_order)]))
