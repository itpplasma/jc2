#!/usr/bin/env python3
"""Exact Q-polynomial structure audit for the frozen 177-row carrier."""
import ast, hashlib, json, pathlib, re, sys
from collections import Counter
from fractions import Fraction
sys.setrecursionlimit(10000)
HERE=pathlib.Path(__file__).resolve().parent
fr=json.loads((HERE/'freeze.json').read_text())
manifest=json.loads((HERE/fr['source_manifest']).read_text())
assert hashlib.sha256((HERE/fr['source_manifest']).read_bytes()).hexdigest()==fr['source_manifest_sha256']
manifest_rows={x['path']:x for x in manifest['sources']}
for item in fr['sources']:
 data=(HERE/item['frozen_copy']).read_bytes()
 row=manifest_rows[item['source_path']]
 assert len(data)==item['bytes']==row['bytes']
 assert hashlib.sha256(data).hexdigest()==item['sha256']==row['sha256']

Poly=dict

def add(a,b,sgn=1):
 r=dict(a)
 for m,c in b.items(): r[m]=r.get(m,Fraction(0))+sgn*c
 return {m:c for m,c in r.items() if c}
def mul(a,b):
 r={}
 for m,c in a.items():
  for n,d in b.items():
   ex=dict(m)
   for v,e in n: ex[v]=ex.get(v,0)+e
   k=tuple(sorted((v,e) for v,e in ex.items() if e))
   r[k]=r.get(k,Fraction(0))+c*d
 return {m:c for m,c in r.items() if c}
def powp(a,n):
 r={():Fraction(1)}
 while n:
  if n&1:r=mul(r,a)
  n//=2
  if n:a=mul(a,a)
 return r
def ev(node):
 if isinstance(node,ast.Expression): return ev(node.body)
 if isinstance(node,ast.Constant) and isinstance(node.value,int): return {():Fraction(node.value)} if node.value else {}
 if isinstance(node,ast.Name): return {((node.id,1),):Fraction(1)}
 if isinstance(node,ast.UnaryOp):
  a=ev(node.operand)
  if isinstance(node.op,ast.UAdd):return a
  if isinstance(node.op,ast.USub):return {m:-c for m,c in a.items()}
 if isinstance(node,ast.BinOp):
  a,b=ev(node.left),ev(node.right)
  if isinstance(node.op,ast.Add):return add(a,b)
  if isinstance(node.op,ast.Sub):return add(a,b,-1)
  if isinstance(node.op,ast.Mult):return mul(a,b)
  if isinstance(node.op,ast.Div):
   if set(b)!={()} or not b[()]:raise ValueError('nonrational divisor')
   return {m:c/b[()] for m,c in a.items()}
  if isinstance(node.op,ast.Pow):
   if set(b)!={()} or b[()]<0 or b[()].denominator!=1:raise ValueError('bad exponent')
   return powp(a,int(b[()]))
 raise ValueError(ast.dump(node))
def parse(s):return ev(ast.parse(s.replace('^','**'),mode='eval'))

sing=(HERE/'sources/unsaturated_radical_quotient.sing').read_text()
varstr=re.search(r'ring\s+R\s*=\s*0,\((.*?)\),dp;',sing,re.S).group(1)
variables=varstr.split(',')
block=re.search(r'ideal\s+I\s*=\s*(.*?);',sing,re.S).group(1)
rows=[parse(x.strip()) for x in block.split(',')]
assert len(variables)==50 and len(rows)==177
want={'a1_0','a1_3','a2_5','b1_0','b1_3','b2_5','b3_7','b4_9','b5_11'}
assert want<=set(variables)
degrees=Counter(max((sum(e for _,e in m) for m in p),default=0) for p in rows)
pivots=[]
for i,p in enumerate(rows,1):
 for var in variables:
  coeff={}
  remainder={}
  for mon,c in p.items():
   ex=dict(mon); n=ex.pop(var,0)
   key=tuple(sorted(ex.items()))
   dest=coeff if n==1 else remainder
   if n>1:
    coeff=None; break
   dest[key]=dest.get(key,Fraction(0))+c
  if coeff is None:continue
  coeff={m:c for m,c in coeff.items() if c}
  if coeff and set(coeff)=={()} and coeff[()]: pivots.append((i,var,coeff[()]))
print('SOURCE_HASHES=PASS')
print('VARS=',len(variables),'ROWS=',len(rows),'TOTAL_DEGREE_COUNTS=',dict(sorted(degrees.items())))
print('RATIONAL_UNIT_PIVOTS=',len(pivots))
byvar=Counter(var for row,var,coeff in pivots)
print('PIVOT_CANDIDATES_BY_VARIABLE=',dict(sorted(byvar.items())))
print('ACTIVE_VARS=',','.join(sorted(want)))
