#!/usr/bin/env python3
"""Exact specialization/search for a point supported on kappa's nine variables."""
import ast,hashlib,json,pathlib,re,sys
from fractions import Fraction
sys.setrecursionlimit(10000)
H=pathlib.Path(__file__).resolve().parent
fr=json.loads((H/'freeze.json').read_text());mp=H/fr['source_manifest'];man=json.loads(mp.read_text())
assert hashlib.sha256(mp.read_bytes()).hexdigest()==fr['source_manifest_sha256']
recs={x['path']:x for x in man['sources']}
for x in fr['sources']:
 d=(H/x['frozen_copy']).read_bytes();r=recs[x['source_path']]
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
rows=[parse(x.strip()) for x in re.search(r'ideal\s+I\s*=\s*(.*?);',src,re.S).group(1).split(',')]
ue=json.loads((H/'sources/inputs/modular-certificate-20260925/unit_elimination.json').read_text())
kappa=parse(ue['kappa_expression'])
active=('a1_0','a1_3','a2_5','b1_0','b1_3','b2_5','b3_7','b4_9','b5_11')
A=set(active)
restricted=[]
for p in rows:
 q={m:c for m,c in p.items() if {v for v,e in m}<=A}
 restricted.append(q)
print('active_support_only_nonzero_rows',sum(bool(p) for p in restricted),'active_support_only_terms',sum(len(p) for p in restricted))
def render(p):
 terms=[]
 for m,c in sorted(p.items()):
  factors=[v if e==1 else f'{v}^{e}' for v,e in m]
  if not factors: terms.append(str(c)); continue
  sign='-' if c<0 else '+'; mag=abs(c)
  if mag!=1:factors.insert(0,str(mag))
  terms.append(('' if not terms else sign)+('-' if not terms and sign=='-' else '')+'*'.join(factors))
 return ''.join(terms) if terms else '0'
order=['a1_0','a1_3','a2_5','b1_0','b1_3','b2_5','b3_7','b4_9','b5_11']
with (H/'active-only.sing').open('w') as f:
 f.write('ring T=0,('+','.join(order)+'),dp;\nideal K=\n')
 nonzero=[render(p) for p in restricted if p]
 for i,expr in enumerate(nonzero): f.write('  '+expr+(';' if i==len(nonzero)-1 else ',')+'\n')
for i,p in enumerate(restricted,1):
 if p and max(sum(e for _,e in m) for m in p)==1: print('LINEAR_ROW',i,render(p))
print('KAPPA_TERMS',len(kappa),'KAPPA_ACTIVE_SUPPORT',set(v for m in kappa for v,e in m)<=A)
